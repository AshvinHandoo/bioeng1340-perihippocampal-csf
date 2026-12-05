# Measuring Fluid Around the Hippocampus in Alzheimer's Disease

**BIOENG 1340: Medical Imaging and Image Analysis — Final Project, Fall 2026**
Department of Bioengineering, Swanson School of Engineering, University of Pittsburgh

Harrison Burd, John Gamal, Ashvin Handoo and Siddharth Nallapothula

---

## Summary

The hippocampus is one of the first brain structures to atrophy in Alzheimer's
disease (AD). As it shrinks, the cerebrospinal fluid (CSF) spaces beside it widen:
the temporal horn of the lateral ventricle, the choroidal fissure and the adjacent
ambient cistern. Radiologists rate this widening by eye with the Scheltens medial
temporal atrophy scale.

This project measures that CSF in 3D. For 16 adults with probable AD and 16 age-
and sex-matched cognitively normal controls from OASIS-1, we counted the CSF voxels
from the OASIS FSL FAST segmentation inside one fixed atlas-space box around each
hippocampal body, normalized the volume to head size, estimated the width of the
CSF spaces from a surface mesh, and compared matched pairs.

**Hypothesis:** perihippocampal CSF volume, normalized to head size, is larger in
probable AD than in matched controls, and the CSF spaces are wider.

## Key results

| Outcome (main boxes) | Probable AD | Control | Paired difference (95% CI) | p |
|---|---|---|---|---|
| Total CSF, % of eTIV (primary) | 0.154 | 0.093 | 0.061 (0.027 to 0.096) | 0.0018 |
| Mean CSF width, mm | 1.98 | 1.73 | 0.25 (0.08 to 0.42) | 0.033 (Bonferroni) |
| Asymmetry index | 0.26 | 0.50 | −0.25 (−0.53 to 0.03) | 0.41 (Bonferroni) |

- The AD participant had more CSF in **14 of 16** matched pairs (paired d<sub>z</sub> = 0.95; Wilcoxon p = 0.0021).
- Higher CSF volume tracked lower MMSE scores (Spearman ρ = −0.57 across all 32; ρ = −0.61 within the AD group). Exploratory.
- With every box face moved outward by two voxels, the primary difference persisted (p = 0.0028); mean width and side B no longer passed correction.

Full results: `results/statistics_results.csv`.

## Repository structure

```
.
├── README.md
├── LICENSE                 MIT license (code)
├── NOTICE.md               rights for documents, figures and OASIS data
├── requirements.txt
├── data/
│   ├── README.md
│   ├── oasis_cross-sectional.xlsx      OASIS-1 clinical spreadsheet
│   ├── participant_selection.xlsx      selection record (Selected_Pairs tab)
│   └── raw/                            unzipped OASIS-1 MRI (not included)
├── src/
│   ├── 01_select_participants.py       eligibility, random draw, sex/age matching
│   ├── 02_perihippocampal_csf_pipeline.py   CSF mask, fixed boxes, volume, shape, QC, STL
│   ├── 03_statistics.py                paired tests, CIs, effect sizes, Bonferroni, MMSE
│   ├── 04_make_figures.py              result figures 1–4
│   └── 05_make_method_figures.py       workflow diagrams, QC grid, 3D surfaces, crops
├── paraview/
│   ├── Manual_Paraview_Steps_trace.py  ParaView 6.2 trace of the manual run (OAS1_0015)
│   └── paraview_batch_perihippocampal_csf.py   the same steps looped over all 32
├── results/
│   ├── perihippocampal_csf_metrics.csv         per-participant measurements (main boxes)
│   ├── perihippocampal_csf_metrics_grow2.csv   same, boxes enlarged by 2 voxels
│   ├── group_summary.csv, group_summary_grow2.csv
│   ├── statistics_results.csv, mmse_correlations.csv
│   ├── selection/                      outputs of 01_select_participants.py
│   └── qc/                             QC image for each of the 32 participants
├── figures/                            all figures used in the slides and poster
│   └── paraview/                       ParaView screenshots from the manual run
├── docs/
│   ├── 01_segmentation_steps_paraview_to_python.txt
│   ├── 02_experimental_setup.txt
│   └── 03_method_rationale.txt
└── deliverables/                       presentation, poster, abstract, specific aims
```

## Data

Raw MRI is not included (see `NOTICE.md`). Download the OASIS-1 cross-sectional
data from https://sites.wustl.edu/oasisbrains/ or use the project Google Drive:

**Project data (Google Drive):** https://drive.google.com/drive/folders/1pEysyLkahqdW6SR_9Y-1sA_NxZZv54ca

Access to the Drive folder is restricted to the project team and course instructor,
because it contains raw OASIS-1 scans and the OASIS Data Use Agreement requires
recipients to accept the same terms. Everyone else should download the data
directly from OASIS.

Unzip the 32 selected subject folders into `data/raw/`. The Drive also holds the
full outputs not stored here (STL surfaces for both box sizes and the enlarged-box
QC images); place them in `results/stl/`, `results/stl_grow2/` and `results/qc_grow2/`.
See `data/README.md` for the expected files.

## Reproducing the analysis

Requires Python 3.10+.

```bash
pip install -r requirements.txt

python src/01_select_participants.py               # 152 eligible -> 16 matched pairs
python src/02_perihippocampal_csf_pipeline.py      # needs data/raw; 32 of 32 sessions
python src/02_perihippocampal_csf_pipeline.py --grow 2   # sensitivity analysis
python src/03_statistics.py                        # results/statistics_results.csv
python src/04_make_figures.py                      # figures/fig1-fig4
python src/05_make_method_figures.py               # workflow, QC grid, 3D surfaces
```

Steps 03 and 04 run from the CSVs already in `results/`, so they work without the
raw MRI. Step 01 prints whether its draw matches `data/participant_selection.xlsx`.

**Checks performed:** the selection script reproduces the recorded 16 pairs
exactly; the pipeline reproduces the submitted per-participant measurements exactly;
and the statistics script reproduces `statistics_results.csv` to floating-point
precision.

### ParaView

The measurement was first done by hand in ParaView 6.2 on OAS1_0010 and OAS1_0015:
Image Reader (unsigned char, dimensions 176 × 208 × 176) → Calculator
(`ImageFile == 1`) → Extract Subset (one box per side) → Contour (0.5) and
Descriptive Statistics (the Sum of `csf` is the CSF voxel count). The recorded trace
is `paraview/Manual_Paraview_Steps_trace.py`; it contains the absolute file paths
of the original session. `paraview/paraview_batch_perihippocampal_csf.py` repeats
the same steps for all 32 participants (View → Python Shell → Run Script, or
`pvpython`). The manual ParaView voxel counts matched the Python pipeline exactly
for both participants (OAS1_0010: 1,857 / 1,414; OAS1_0015: 1,132 / 1,474). Step-by-step
instructions are in `docs/01_segmentation_steps_paraview_to_python.txt`.

## Method in brief

1. **Participants (OASIS-1, first visits, ages 65–85, CDR recorded):** 152 eligible
   (68 controls, 84 probable AD). Sixteen with probable AD (CDR ≥ 0.5) drawn at
   random (seed 1340); each matched to the unused control of the same sex closest
   in age (≤ 3 years).
2. **CSF mask:** FSL FAST label 1 in Talairach atlas space (1 mm voxels).
3. **Fixed boxes (voxel indices, inclusive), identical for everyone:**
   side A x 48–69, y 92–106, z 50–72; side B x 106–127, same y and z
   (B mirrors A across the midline). Each box is 22 × 15 × 23 = 7,590 voxels,
   a 15 mm coronal slab through the hippocampal body.
4. **Volume:** CSF voxels × 1 mm³ ÷ atlas scaling factor (ASF) = native volume;
   ÷ (eTIV × 1000) × 100 = % of eTIV. Primary outcome: sides A + B.
5. **Shape:** marching cubes on the boxed mask (Gaussian σ = 0.5 voxel, closed at
   the box faces) → surface area, surface-area-to-volume ratio and mean CSF
   width ≈ 2 × volume ÷ area. Asymmetry = (A − B) / mean(A, B).
6. **Statistics:** paired t-test on matched pairs (Wilcoxon signed-rank as a check),
   95% CI and d<sub>z</sub>; Bonferroni correction for five secondary outcomes;
   Spearman correlation with MMSE (exploratory). Sensitivity: every box face moved
   outward by two voxels.

Sides are labeled A and B because left/right orientation was not confirmed from the
image headers. The reasoning behind each choice is in `docs/03_method_rationale.txt`.

## Limitations

- The fixed box captures a varying amount of ambient cistern from person to person.
- All-or-nothing voxel labels undercount thin CSF spaces, mostly in controls.
- The box covers only the hippocampal body, not the head or tail.
- One time point; 16 pairs; most of the AD group is very mild (CDR 0.5).

## References

1. Marcus DS, et al. Open Access Series of Imaging Studies (OASIS): cross-sectional MRI data in young, middle aged, nondemented, and demented older adults. *J Cogn Neurosci*. 2007;19:1498–1507.
2. Zhang Y, Brady M, Smith S. Segmentation of brain MR images through a hidden Markov random field model and the expectation-maximization algorithm. *IEEE Trans Med Imaging*. 2001;20:45–57.
3. Scheltens P, et al. Atrophy of medial temporal lobes on MRI in "probable" Alzheimer's disease and normal ageing. *J Neurol Neurosurg Psychiatry*. 1992;55:967–972.
4. Buckner RL, et al. A unified approach for morphometric and functional data analysis in young, old, and demented adults using automated atlas-based head size normalization. *NeuroImage*. 2004;23:724–738.

## Acknowledgments

Data were provided by OASIS. OASIS-1: Cross-Sectional: Principal Investigators:
D. Marcus, R. Buckner, J. Csernansky, J. Morris; P50 AG05681, P01 AG03991,
P01 AG026276, R01 AG021910, P20 MH071616, U24 RR021382.

## License

Code (`src/`, `paraview/`): MIT License — see `LICENSE`.
Documents, figures, slides and poster: © 2026 the authors, all rights reserved.
OASIS data: subject to the OASIS Data Use Agreement. Details in `NOTICE.md`.
