"""
Step 3 - Matched-pair statistics.

For each run (main boxes and boxes enlarged by two voxels) and each outcome:
  - group means and SDs
  - paired difference (AD minus matched control) with its 95% CI
  - paired t-test and Wilcoxon signed-rank test
  - Bonferroni correction (x5) for the five secondary outcomes
  - paired effect size d_z (mean difference / SD of differences) and a
    between-group d (mean difference / pooled SD)
  - number of pairs in which the AD participant is higher
Also reports Spearman correlations of total CSF with MMSE.

Usage (from the repository root):
    python src/03_statistics.py

Outputs:
    results/statistics_results.csv
    results/mmse_correlations.csv
"""
import argparse
import os

import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OUTCOMES = [  # (tier, outcome)
    ('primary', 'total_csf_pct_eTIV'),
    ('secondary', 'A_csf_pct_eTIV'),
    ('secondary', 'B_csf_pct_eTIV'),
    ('secondary', 'mean_width_mm'),
    ('secondary', 'SA_V'),
    ('secondary', 'asymmetry_A_minus_B'),
    ('supplementary', 'abs_asym'),
]
N_SECONDARY = sum(t == 'secondary' for t, _ in OUTCOMES)


def add_derived(m):
    m = m.copy()
    m['mean_width_mm'] = (m.A_mean_width_mm + m.B_mean_width_mm) / 2
    m['SA_V'] = (m.A_SA_V_per_mm + m.B_SA_V_per_mm) / 2
    m['abs_asym'] = m.asymmetry_A_minus_B.abs()
    return m


def paired_stats(ad, co):
    d = ad - co
    n = len(d)
    se = d.std(ddof=1) / np.sqrt(n)
    ci = d.mean() + np.array([-1, 1]) * stats.t.ppf(0.975, n - 1) * se
    t = stats.ttest_rel(ad, co)
    w = stats.wilcoxon(ad, co)
    pooled = np.sqrt((ad.var(ddof=1) + co.var(ddof=1)) / 2)
    return dict(AD_mean=ad.mean(), AD_sd=ad.std(ddof=1), Ctl_mean=co.mean(), Ctl_sd=co.std(ddof=1),
                mean_diff=d.mean(), ci_lo=ci[0], ci_hi=ci[1], t=t.statistic, p_t=t.pvalue,
                p_wilcoxon=w.pvalue, d_z=d.mean() / d.std(ddof=1),
                d_between_pooled=d.mean() / pooled, pairs_AD_higher=int((d > 0).sum()))


def analyze(metrics, pairs, run):
    m = add_derived(metrics).set_index('ID')
    rows = []
    for tier, out in OUTCOMES:
        ad = m.loc[pairs['AD ID'], out].to_numpy(float)
        co = m.loc[pairs['Control ID'], out].to_numpy(float)
        r = dict(run=run, tier=tier, outcome=out, **paired_stats(ad, co))
        r['p_bonf5'] = min(1.0, r['p_t'] * N_SECONDARY) if tier == 'secondary' else np.nan
        rows.append(r)
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--results', default=os.path.join(ROOT, 'results'))
    p.add_argument('--selection', default=os.path.join(ROOT, 'data', 'participant_selection.xlsx'))
    a = p.parse_args()
    pairs = pd.read_excel(a.selection, sheet_name='Selected_Pairs')[['Pair', 'AD ID', 'Control ID']]

    rows, cors = [], []
    for run, fn in (('main', 'perihippocampal_csf_metrics.csv'), ('grow2', 'perihippocampal_csf_metrics_grow2.csv')):
        m = pd.read_csv(os.path.join(a.results, fn))
        rows += analyze(m, pairs, run)
        for label, sub in (('all 32', m), ('AD only', m[m.Group == 'AD'])):
            r = stats.spearmanr(sub.MMSE, sub.total_csf_pct_eTIV)
            cors.append(dict(run=run, sample=label, n=len(sub), spearman_rho=r.statistic, p=r.pvalue))

    cols = ['run', 'tier', 'outcome', 'AD_mean', 'AD_sd', 'Ctl_mean', 'Ctl_sd', 'mean_diff', 'ci_lo', 'ci_hi',
            't', 'p_t', 'p_wilcoxon', 'p_bonf5', 'd_z', 'd_between_pooled', 'pairs_AD_higher']
    res = pd.DataFrame(rows)[cols]
    res.to_csv(os.path.join(a.results, 'statistics_results.csv'), index=False)
    pd.DataFrame(cors).to_csv(os.path.join(a.results, 'mmse_correlations.csv'), index=False)

    pr = res[(res.run == 'main') & (res.tier == 'primary')].iloc[0]
    print(f"Primary (main boxes): AD {pr.AD_mean:.3f} vs control {pr.Ctl_mean:.3f} % eTIV; "
          f"diff {pr.mean_diff:.3f} (95% CI {pr.ci_lo:.3f} to {pr.ci_hi:.3f}), p = {pr.p_t:.4f}, "
          f"d_z = {pr.d_z:.2f}, AD higher in {pr.pairs_AD_higher} of {len(pairs)} pairs")
    print(pd.DataFrame(cors).round(4).to_string(index=False))


if __name__ == '__main__':
    main()
