"""
Step 1 - Participant selection (OASIS-1 cross-sectional).

Reproduces the selection recorded in data/participant_selection.xlsx:
  1. Keep first visits only (IDs ending in _MR1; the _MR2 rows are repeat scans).
  2. Keep ages 65-85 with a recorded Clinical Dementia Rating (CDR).
     Control = CDR 0; probable AD = CDR >= 0.5.
  3. Give every eligible person a random number (numpy default_rng, seed 1340),
     in spreadsheet order.
  4. Select the 16 probable-AD participants with the lowest random numbers.
  5. In that order, match each to the unused control of the same sex with the
     closest age (ties broken by the lower random number).

Usage (from the repository root):
    python src/01_select_participants.py

Outputs:
    results/selection/eligible_participants.csv
    results/selection/selected_pairs.csv
"""
import argparse
import os

import numpy as np
import pandas as pd

SEED, N_AD, AGE_MIN, AGE_MAX = 1340, 16, 65, 85
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def select(demo):
    mr1 = demo[demo.ID.str.endswith('_MR1')]
    el = mr1[(mr1.Age >= AGE_MIN) & (mr1.Age <= AGE_MAX) & mr1.CDR.notna()].copy()
    el['Group'] = np.where(el.CDR == 0, 'Control', 'AD')
    rng = np.random.default_rng(SEED)
    el['Random'] = rng.random(len(el)).round(6)

    ad = el[el.Group == 'AD'].sort_values('Random').head(N_AD)
    pool = el[el.Group == 'Control'].copy()
    pairs = []
    for k, (_, a) in enumerate(ad.iterrows(), 1):
        c = pool[pool['M/F'] == a['M/F']].copy()
        c['age_diff'] = (c.Age - a.Age).abs()
        best = c.sort_values(['age_diff', 'Random']).iloc[0]
        pairs.append({'Pair': k, 'AD ID': a.ID, 'Sex': a['M/F'], 'AD Age': a.Age,
                      'AD CDR': a.CDR, 'AD MMSE': a.MMSE, 'Control ID': best.ID,
                      'Control Age': best.Age, 'Control MMSE': best.MMSE,
                      'Age difference (yr)': int(best.age_diff)})
        pool = pool.drop(best.name)
    el['Rank in group'] = el.groupby('Group')['Random'].rank(method='first').astype(int)
    return el, pd.DataFrame(pairs)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--demographics', default=os.path.join(ROOT, 'data', 'oasis_cross-sectional.xlsx'))
    p.add_argument('--record', default=os.path.join(ROOT, 'data', 'participant_selection.xlsx'),
                   help='existing selection workbook to check against (optional)')
    p.add_argument('--out', default=os.path.join(ROOT, 'results', 'selection'))
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)

    el, pairs = select(pd.read_excel(a.demographics))
    cols = ['ID', 'M/F', 'Age', 'CDR', 'MMSE', 'eTIV', 'ASF', 'Group', 'Random', 'Rank in group']
    el[cols].sort_values(['Group', 'Random']).to_csv(
        os.path.join(a.out, 'eligible_participants.csv'), index=False)
    pairs.to_csv(os.path.join(a.out, 'selected_pairs.csv'), index=False)

    print(f"Eligible: {len(el)} ({(el.Group == 'Control').sum()} controls, "
          f"{(el.Group == 'AD').sum()} probable AD)")
    print(f"Selected: {len(pairs)} pairs; largest age gap {pairs['Age difference (yr)'].max()} years")
    if os.path.exists(a.record):
        rec = pd.read_excel(a.record, sheet_name='Selected_Pairs')
        same = (list(rec['AD ID']) == list(pairs['AD ID'])
                and list(rec['Control ID']) == list(pairs['Control ID']))
        print('Matches data/participant_selection.xlsx:', same)


if __name__ == '__main__':
    main()
