"""
Step 4 - Result figures used in the slides and poster.

  fig1_total_csf_paired.png   total perihippocampal CSF, matched pairs joined
  fig2_mean_width_paired.png  estimated mean CSF width, matched pairs joined
  fig3_csf_vs_mmse.png        total CSF vs. MMSE (x jittered for display only)
  fig4_sensitivity.png        main vs. enlarged boxes: agreement and effect sizes

Usage (from the repository root, after src/03_statistics.py):
    python src/04_make_figures.py
"""
import argparse
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RED, BLUE, ORANGE = '#C0392B', '#2C6FBB', '#E08A1E'
plt.rcParams['font.family'] = 'DejaVu Sans'


def load(results, selection, fn):
    m = pd.read_csv(os.path.join(results, fn))
    m['mean_width_mm'] = (m.A_mean_width_mm + m.B_mean_width_mm) / 2
    pairs = pd.read_excel(selection, sheet_name='Selected_Pairs')
    return m.set_index('ID'), pairs


def paired_plot(ad, co, ylabel, title, note, fn):
    n = len(ad)
    fig, ax = plt.subplots(figsize=(5.2, 5.0), dpi=200)
    for a, c in zip(ad, co):
        ax.plot([0, 1], [c, a], color='#ADADAD', lw=1, zorder=1)
    ax.scatter(np.zeros(n), co, s=60, color=BLUE, edgecolor='white', zorder=3)
    ax.scatter(np.ones(n), ad, s=60, color=RED, edgecolor='white', zorder=3)
    ax.plot([-.2, .2], [co.mean()] * 2, color=BLUE, lw=3, zorder=2)
    ax.plot([.8, 1.2], [ad.mean()] * 2, color=RED, lw=3, zorder=2)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f'Control\n(n = {n})', f'AD\n(n = {n})'], fontsize=11)
    ax.set_xlim(-.5, 1.5)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_title(title, fontsize=12, pad=52)
    ax.text(.5, 1.01, note, transform=ax.transAxes, ha='center', va='bottom', fontsize=8.5, linespacing=1.25)
    lo, hi = min(co.min(), ad.min()), max(co.max(), ad.max())
    pad = (hi - lo) * 0.12
    ax.set_ylim(lo - pad, hi + pad)
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(fn, facecolor='white')
    plt.close(fig)


def paired_numbers(ad, co):
    d = ad - co
    n = len(d)
    ci = d.mean() + np.array([-1, 1]) * stats.t.ppf(.975, n - 1) * d.std(ddof=1) / np.sqrt(n)
    return d.mean(), ci, stats.ttest_rel(ad, co).pvalue, d.mean() / d.std(ddof=1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--results', default=os.path.join(ROOT, 'results'))
    p.add_argument('--selection', default=os.path.join(ROOT, 'data', 'participant_selection.xlsx'))
    p.add_argument('--out', default=os.path.join(ROOT, 'figures'))
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    m, pairs = load(a.results, a.selection, 'perihippocampal_csf_metrics.csv')
    g, _ = load(a.results, a.selection, 'perihippocampal_csf_metrics_grow2.csv')
    AD, CO = list(pairs['AD ID']), list(pairs['Control ID'])

    # ---- Figure 1: total CSF ----
    ad, co = m.loc[AD, 'total_csf_pct_eTIV'].to_numpy(), m.loc[CO, 'total_csf_pct_eTIV'].to_numpy()
    d, ci, pv, dz = paired_numbers(ad, co)
    paired_plot(ad, co, 'Perihippocampal CSF, both sides (% of eTIV)',
                'Total perihippocampal CSF\n(16 matched pairs; lines join pairs)',
                f'paired t-test p = {pv:.4f}\nmean diff {d:.3f} percentage points of eTIV\n'
                f'(95% CI {ci[0]:.3f} to {ci[1]:.3f}), d$_z$ = {dz:.2f}',
                os.path.join(a.out, 'fig1_total_csf_paired.png'))

    # ---- Figure 2: mean CSF width ----
    ad, co = m.loc[AD, 'mean_width_mm'].to_numpy(), m.loc[CO, 'mean_width_mm'].to_numpy()
    d, ci, pv, dz = paired_numbers(ad, co)
    paired_plot(ad, co, 'Mean CSF width (mm), average of sides A and B',
                'Mean CSF width\n(16 matched pairs; lines join pairs)',
                f'paired t-test p = {pv:.4f} (uncorrected)\nmean diff {d:.2f} mm\n'
                f'(95% CI {ci[0]:.2f} to {ci[1]:.2f}), d$_z$ = {dz:.2f}',
                os.path.join(a.out, 'fig2_mean_width_paired.png'))

    # ---- Figure 3: CSF vs. MMSE ----
    rng = np.random.default_rng(3)
    fig, ax = plt.subplots(figsize=(5.6, 4.6), dpi=200)
    for grp, col in (('Control', BLUE), ('AD', RED)):
        s = m[m.Group == grp]
        ax.scatter(s.MMSE + rng.uniform(-.35, .35, len(s)), s.total_csf_pct_eTIV, s=55, color=col,
                   alpha=.8, edgecolor='white', label=f'{grp} (n={len(s)})')
    r_all = stats.spearmanr(m.MMSE, m.total_csf_pct_eTIV)
    sub = m[m.Group == 'AD']
    r_ad = stats.spearmanr(sub.MMSE, sub.total_csf_pct_eTIV)
    ax.text(.02, .03, f'Spearman ρ = {r_all.statistic:.2f}, p = {r_all.pvalue:.4f} (all {len(m)})\n'
            f'ρ = {r_ad.statistic:.2f}, p = {r_ad.pvalue:.3f} (AD only, n = {len(sub)})',
            transform=ax.transAxes, fontsize=9)
    ax.set_xlabel('MMSE score (points jittered slightly for display)', fontsize=11)
    ax.set_ylabel('Perihippocampal CSF, both sides (% of eTIV)', fontsize=11)
    ax.set_title('Perihippocampal CSF vs. cognitive score', fontsize=12)
    ax.legend(frameon=False, fontsize=10)
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, 'fig3_csf_vs_mmse.png'), facecolor='white')
    plt.close(fig)

    # ---- Figure 4: sensitivity analysis ----
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.3), dpi=200, gridspec_kw=dict(width_ratios=[1, 1.15]))
    ids = m.index
    r = stats.pearsonr(m.loc[ids, 'total_csf_pct_eTIV'], g.loc[ids, 'total_csf_pct_eTIV'])
    for grp, col in (('Control', BLUE), ('AD', RED)):
        s = ids[m.loc[ids, 'Group'] == grp]
        ax1.scatter(m.loc[s, 'total_csf_pct_eTIV'], g.loc[s, 'total_csf_pct_eTIV'], s=40, color=col,
                    edgecolor='white', label=grp)
    ax1.set_xlabel('Main box: total CSF (% eTIV)')
    ax1.set_ylabel('Enlarged box (+2 voxels): total CSF (% eTIV)')
    ax1.set_title(f'Agreement between box sizes\nPearson r = {r.statistic:.2f}', fontsize=11)
    ax1.legend(frameon=False)
    ax1.spines[['top', 'right']].set_visible(False)

    for df in (m, g):
        df['SA_V'] = (df.A_SA_V_per_mm + df.B_SA_V_per_mm) / 2
    rows = [('Total CSF', 'total_csf_pct_eTIV'), ('Side A CSF', 'A_csf_pct_eTIV'), ('Side B CSF', 'B_csf_pct_eTIV'),
            ('Mean CSF width', 'mean_width_mm'), ('SA:V ratio', 'SA_V'), ('Asymmetry', 'asymmetry_A_minus_B')]
    for j, (lab, col) in enumerate(rows):
        for df, colr, mk, off, name in ((m, '#222222', 'o', 0.12, 'Main box'), (g, ORANGE, 's', -0.12, 'Enlarged box')):
            adv, cov = df.loc[AD, col].to_numpy(), df.loc[CO, col].to_numpy()
            dd = adv - cov
            sd = dd.std(ddof=1)
            _, ci, _, dz = paired_numbers(adv, cov)
            ax2.errorbar(dz, j + off, xerr=[[dz - ci[0] / sd], [ci[1] / sd - dz]], fmt=mk, color=colr,
                         capsize=3, ms=6, label=name if j == 0 else None)
    ax2.axvline(0, color='#888888', lw=1)
    ax2.set_yticks(range(len(rows)))
    ax2.set_yticklabels([r_[0] for r_ in rows])
    ax2.invert_yaxis()
    ax2.set_xlabel('Paired effect size d$_z$ (AD minus control), 95% CI')
    ax2.set_title('Conclusions under both box sizes', fontsize=11)
    ax2.legend(frameon=False, loc='upper left')
    ax2.spines[['top', 'right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, 'fig4_sensitivity.png'), facecolor='white')
    plt.close(fig)
    print('Figures written to', a.out)


if __name__ == '__main__':
    main()
