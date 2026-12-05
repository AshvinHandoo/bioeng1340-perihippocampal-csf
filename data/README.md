# Data

| File | What it is |
|---|---|
| `oasis_cross-sectional.xlsx` | OASIS-1 cross-sectional clinical spreadsheet (one row per session: age, sex, CDR, MMSE, eTIV, ASF, nWBV). |
| `participant_selection.xlsx` | Record of the participant selection. Tabs: `Summary`, `Eligible` (152 eligible people with random numbers and ranks) and `Selected_Pairs` (the 16 matched pairs). The analysis scripts read the `Selected_Pairs` tab. |
| `raw/` | **Not included.** Put the unzipped OASIS-1 subject folders here (see below). |

## Raw MRI (not in this repository)

The raw OASIS-1 images are not redistributed here. Download them from OASIS
(https://sites.wustl.edu/oasisbrains/) under the OASIS Data Use Agreement, or
from the project Google Drive (https://drive.google.com/drive/folders/1pEysyLkahqdW6SR_9Y-1sA_NxZZv54ca;
access restricted to the project team and course instructor), and unzip the 32 selected subject folders into
`data/raw/`:

```
data/raw/
  OAS1_0010_MR1/
    FSL_SEG/OAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fseg.img (+ .hdr)
    PROCESSED/MPRAGE/T88_111/OAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc.img (+ .hdr)
    ...
  OAS1_0015_MR1/
    ...
```

The pipeline searches `data/raw/` recursively, so the exact folder nesting does
not matter. Some sessions are named `mpr_n3` instead of `mpr_n4` (three scans
averaged instead of four); both are handled.

Files used per participant:

- `..._t88_masked_gfc_fseg.img` — FSL FAST tissue labels (0 background, 1 CSF,
  2 gray matter, 3 white matter), 176 × 208 × 176 voxels, 1 mm, uint8, Talairach atlas space.
- `..._t88_masked_gfc.img` — T1-weighted image in the same space (int16, big-endian),
  used only for the quality-control images.

See `NOTICE.md` for the terms that apply to OASIS data.
