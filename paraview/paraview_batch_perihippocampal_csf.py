# BIOENG 1340 Group 3 - ParaView batch version of the GUI workflow
# Same steps as the manual run: Image Reader -> Calculator (csf) ->
# Extract Subset (fixed box) -> Contour (STL) -> count CSF voxels.
#
# Run in ParaView: View > Python Shell > Run Script
#   (written against ParaView 6.2; property names taken from Manual_Paraview_Steps_trace.py)
#   or in Terminal: /Applications/ParaView-<version>.app/Contents/bin/pvpython paraview_batch_perihippocampal_csf.py
#
# PATHS ------------------------------------------------------------------
# Defaults assume the repository layout (data/raw and results/paraview).
# ParaView's "Run Script" does not always define __file__, so edit REPO if needed.
import os
try:
    REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
except NameError:
    REPO = os.getcwd()
DATA_DIR = os.path.join(REPO, 'data', 'raw')         # unzipped OAS1_xxxx_MR1 folders
OUT_DIR  = os.path.join(REPO, 'results', 'paraview')  # STL files and voxel-count CSV
IDS = ['OAS1_0010_MR1',
       'OAS1_0015_MR1',
       'OAS1_0030_MR1',
       'OAS1_0039_MR1',
       'OAS1_0053_MR1',
       'OAS1_0064_MR1',
       'OAS1_0067_MR1',
       'OAS1_0075_MR1',
       'OAS1_0113_MR1',
       'OAS1_0124_MR1',
       'OAS1_0184_MR1',
       'OAS1_0205_MR1',
       'OAS1_0210_MR1',
       'OAS1_0233_MR1',
       'OAS1_0234_MR1',
       'OAS1_0255_MR1',
       'OAS1_0256_MR1',
       'OAS1_0259_MR1',
       'OAS1_0300_MR1',
       'OAS1_0303_MR1',
       'OAS1_0315_MR1',
       'OAS1_0338_MR1',
       'OAS1_0339_MR1',
       'OAS1_0343_MR1',
       'OAS1_0354_MR1',
       'OAS1_0355_MR1',
       'OAS1_0365_MR1',
       'OAS1_0380_MR1',
       'OAS1_0382_MR1',
       'OAS1_0423_MR1',
       'OAS1_0424_MR1',
       'OAS1_0452_MR1']   # all 32 selected sessions
# -----------------------------------------------------------------------

import os, glob, csv
from paraview.simple import *
from paraview import servermanager
from vtk.numpy_interface import dataset_adapter as dsa

BOX = {'A': [48, 69, 92, 106, 50, 72],
       'B': [106, 127, 92, 106, 50, 72]}

os.makedirs(OUT_DIR, exist_ok=True)
rows = []
for sid in IDS:
    hits = sorted(glob.glob(os.path.join(DATA_DIR, '**', sid + '_mpr_n*_anon_111_t88_masked_gfc_fseg.img'), recursive=True))
    if not hits:
        print(sid, ': fseg not found, skipped')
        continue

    # Step 1 - Image Reader (property names taken from the ParaView 6.2 trace)
    reader = ImageReader(FileNames=[hits[0]])
    reader.Set(
        DataScalarType='unsigned char',
        Dimensions=[176, 208, 176],
    )

    # Step 2 - Calculator: csf = 1 for CSF voxels, 0 otherwise
    calc = Calculator(Input=reader)
    calc.ResultArrayName = 'csf'
    calc.Function = 'ImageFile == 1'

    row = {'ID': sid}
    for side, voi in BOX.items():
        # Step 3 - Extract Subset: the fixed box
        sub = ExtractSubset(Input=calc)
        sub.VOI = voi
        sub.UpdatePipeline()

        # Step 4 - count CSF voxels (same number as the Sum in Descriptive Statistics)
        data = dsa.WrapDataObject(servermanager.Fetch(sub))
        row[side + '_csf_voxels'] = int(data.PointData['csf'].sum())

        # Step 5 - Contour at 0.5 and save the surface
        con = Contour(Input=sub)
        con.ContourBy = ['POINTS', 'csf']
        con.Isosurfaces = [0.5]
        os.makedirs(os.path.join(OUT_DIR, 'stl_paraview'), exist_ok=True)
        SaveData(os.path.join(OUT_DIR, 'stl_paraview', sid + '_box_' + side + '.stl'), proxy=con)

        Delete(con); Delete(sub)

    Delete(calc); Delete(reader)
    rows.append(row)
    print(sid, ': A =', row['A_csf_voxels'], ' B =', row['B_csf_voxels'])

with open(os.path.join(OUT_DIR, 'paraview_csf_voxel_counts.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['ID', 'A_csf_voxels', 'B_csf_voxels'])
    w.writeheader()
    w.writerows(rows)
print('Done:', len(rows), 'sessions ->', OUT_DIR)
