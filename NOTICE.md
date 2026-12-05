# Copyright and rights notice

Copyright © 2026 Harrison Burd, John Gamal, Ashvin Handoo and Siddharth Nallapothula.

This repository contains three kinds of material, each under different terms.

## 1. Source code: MIT License

Everything in `src/` and `paraview/` is released under the MIT License (see `LICENSE`).
You may use, modify and redistribute the code as long as the copyright notice and
license text are kept.

## 2. Documents, figures, slides and poster: all rights reserved

The files in `docs/`, `deliverables/` and `figures/` (written methods, the abstract,
the specific aims page, the presentation, the poster and all figures) are the
original work of the authors, prepared for BIOENG 1340: Medical Imaging and Image
Analysis at the University of Pittsburgh (Fall 2026). All rights are reserved.
They may be viewed for review and grading. Reuse, reproduction or submission of
this material in whole or in part requires written permission from the authors.

## 3. OASIS-1 data and values derived from it

The MRI data, clinical variables (age, sex, CDR, MMSE, eTIV, ASF) and FSL FAST
segmentations come from the Open Access Series of Imaging Studies (OASIS-1),
https://sites.wustl.edu/oasisbrains/. They remain subject to the OASIS Data Use
Agreement and are not covered by this repository's license.

- Raw MRI files are **not** included. Obtain them from OASIS.
- `data/oasis_cross-sectional.xlsx` is the OASIS-1 clinical spreadsheet, included
  so the analysis can be reproduced. `data/participant_selection.xlsx` and the
  files in `results/` contain values derived from OASIS-1.
- Any use of these data must acknowledge OASIS as requested by the OASIS
  investigators:

> Data were provided by OASIS. OASIS-1: Cross-Sectional: Principal Investigators:
> D. Marcus, R. Buckner, J. Csernansky, J. Morris; P50 AG05681, P01 AG03991,
> P01 AG026276, R01 AG021910, P20 MH071616, U24 RR021382.

and cite: Marcus DS, Wang TH, Parker J, Csernansky JG, Morris JC, Buckner RL.
Open Access Series of Imaging Studies (OASIS): cross-sectional MRI data in young,
middle aged, nondemented, and demented older adults. *J Cogn Neurosci*.
2007;19(9):1498–1507.

## Third-party software

The analysis uses ParaView, NumPy, pandas, SciPy, scikit-image, matplotlib,
openpyxl and Pillow under their own licenses. None of them is redistributed here.
