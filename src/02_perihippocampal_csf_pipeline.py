"""
BIOENG 1340 Group 3 - Perihippocampal CSF pipeline (OASIS-1)

Measures the CSF inside one fixed atlas-space box around each hippocampus:
temporal horn + choroidal fissure + adjacent ambient cistern. This is a
quantitative analog of the Scheltens medial temporal atrophy (MTA) scale.

Steps per subject (no manual input):
  1. Load the FSL FAST segmentation (atlas space, 1 mm) and the T1 for QC.
  2. Binary CSF mask: label 1.
  3. Keep CSF inside the fixed box for each side (same box for every subject).
  4. Volume  = CSF voxel count (1 mm^3 each); native = atlas / ASF; % of eTIV.
  5. Surface = marching cubes on the boxed mask -> surface area, SA:V,
     mean CSF width (2V/A), saved as .stl.
  6. QC image: coronal slices with the box and the counted CSF overlaid.

Usage (from the repository root):
  python src/02_perihippocampal_csf_pipeline.py              # main run
  python src/02_perihippocampal_csf_pipeline.py --grow 2     # sensitivity run
Defaults:
  --data          data/raw   (unzipped OASIS-1 subject folders, OAS1_xxxx_MR1/...)
  --demographics  data/oasis_cross-sectional.xlsx
  --selection     data/participant_selection.xlsx (Selected_Pairs tab)
  --out           results
  DATA_DIR is searched recursively, so unzipped subject folders or loose
  fseg / T1 files both work. Use --ids OAS1_0001_MR1 OAS1_0010_MR1 to run
  specific sessions instead of the 32 selected participants.
"""
import argparse, glob, os, struct
import numpy as np, pandas as pd, scipy.ndimage as nd
from skimage import measure
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle

DIM = (176, 208, 176)                       # OASIS-1 T88_111 atlas grid, 1 mm
# Fixed boxes, voxel indices, inclusive: (x0, x1, y0, y1, z0, z1).
# Side B mirrors side A about the atlas midline (x = 87.5).
# y 92-106 = 15 mm coronal slab through the hippocampal body.
BOX = {'A': (48, 69, 92, 106, 50, 72),
       'B': (106, 127, 92, 106, 50, 72)}
QC_SLICES = (94, 99, 104)


def find(data, sid, pattern):
    hits = sorted(glob.glob(os.path.join(data, '**', f'{sid}{pattern}'), recursive=True))
    return hits[0] if hits else None


def load(path, dtype):
    return np.fromfile(path, dtype).reshape(DIM, order='F')


def in_box(mask, b):
    x0, x1, y0, y1, z0, z1 = b
    out = np.zeros(DIM, bool)
    out[x0:x1+1, y0:y1+1, z0:z1+1] = mask[x0:x1+1, y0:y1+1, z0:z1+1]
    return out


def surface(m):
    """Closed surface of the boxed CSF (padding closes it at the box faces)."""
    v, f, _, _ = measure.marching_cubes(np.pad(nd.gaussian_filter(m.astype(float), 0.5), 1), 0.5)
    return v - 1, f


def write_stl(fn, v, f):
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    with open(fn, 'wb') as h:
        h.write(b'perihippocampal CSF'.ljust(80, b' '))
        h.write(struct.pack('<I', len(f)))
        for t, nn in zip(tri, n):
            h.write(struct.pack('<12fH', *nn, *t.ravel(), 0))


def qc_image(fn, sid, t1, masks, label):
    fig, ax = plt.subplots(1, len(QC_SLICES), figsize=(4.2 * len(QC_SLICES), 3.3))
    x0, x1, z0, z1 = 36, 140, 40, 84
    ext = (x0 - .5, x1 - .5, z0 - .5, z1 - .5)
    for a, y in zip(ax, QC_SLICES):
        a.imshow(t1[x0:x1, y, z0:z1].T, origin='lower', cmap='gray', vmin=0,
                 vmax=np.percentile(t1[t1 > 0], 99), extent=ext, interpolation='nearest')
        for side, c in (('A', '#e8423f'), ('B', '#2f8fe8')):
            m = masks[side][x0:x1, y, z0:z1].T
            a.imshow(np.ma.masked_where(~m, np.ones(m.shape)), origin='lower',
                     cmap=ListedColormap([c]), alpha=.65, extent=ext, interpolation='nearest')
            b = BOX[side]
            a.add_patch(Rectangle((b[0] - .5, b[4] - .5), b[1] - b[0] + 1, b[5] - b[4] + 1,
                                  fill=False, ec='#ffd24a', ls='--', lw=1.2))
        a.set_title(f'y = {y}', fontsize=10)
        a.axis('off')
    fig.suptitle(f'{sid}  {label}   red = side A, blue = side B', fontsize=10)
    fig.tight_layout()
    fig.savefig(fn, dpi=110)
    plt.close(fig)


def run(sid, data, demo, out, groups, tag=''):
    fseg = find(data, sid, '_mpr_n*_anon_111_t88_masked_gfc_fseg.img')
    t1p = find(data, sid, '_mpr_n*_anon_111_t88_masked_gfc.img')
    if fseg is None:
        print(f'  {sid}: fseg file not found, skipped')
        return None
    csf = load(fseg, np.uint8) == 1
    t1 = load(t1p, '>i2').astype(float) if t1p else (load(fseg, np.uint8) * 400.0)
    d = demo.loc[sid]
    asf, etiv = float(d['ASF']), float(d['eTIV'])
    row = dict(ID=sid, Group=groups.get(sid, 'AD' if d['CDR'] > 0 else 'Control'),
               Age=int(d['Age']), Sex=d['M/F'], CDR=float(d['CDR']), MMSE=d['MMSE'],
               eTIV_cm3=etiv, ASF=asf)
    masks = {}
    for side in 'AB':
        m = in_box(csf, BOX[side])
        masks[side] = m
        vox = int(m.sum())
        v, f = surface(m)
        tri = v[f]
        area = 0.5 * np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1).sum()
        native_v = vox / asf                          # mm^3
        native_a = area / asf ** (2 / 3)              # mm^2
        x0, x1, y0, y1, z0, z1 = BOX[side]
        row.update({f'{side}_csf_voxels': vox,
                    f'{side}_csf_native_mm3': round(native_v, 1),
                    f'{side}_csf_pct_eTIV': round(native_v / (etiv * 1000) * 100, 4),
                    f'{side}_csf_fraction_of_box': round(vox / ((x1-x0+1)*(y1-y0+1)*(z1-z0+1)), 4),
                    f'{side}_surface_area_mm2': round(native_a, 1),
                    f'{side}_SA_V_per_mm': round(native_a / native_v, 3) if vox else np.nan,
                    f'{side}_mean_width_mm': round(2 * native_v / native_a, 2) if vox else np.nan})
        write_stl(os.path.join(out, 'stl' + tag, f'{sid}_perihippocampal_csf_{side}.stl'), v, f)
    a, b = row['A_csf_native_mm3'], row['B_csf_native_mm3']
    row['total_csf_pct_eTIV'] = round(row['A_csf_pct_eTIV'] + row['B_csf_pct_eTIV'], 4)
    row['asymmetry_A_minus_B'] = round((a - b) / ((a + b) / 2), 3)
    qc_image(os.path.join(out, 'qc' + tag, f'{sid}_qc.png'), sid, t1, masks,
             f"{row['Group']}, CDR {row['CDR']:g}")
    print(f"  {sid}: A {row['A_csf_native_mm3']:.0f} mm3, B {row['B_csf_native_mm3']:.0f} mm3")
    return row


def main():
    p = argparse.ArgumentParser()
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # repository root
    p.add_argument('--data', default=os.path.join(R, 'data', 'raw'))
    p.add_argument('--demographics', default=os.path.join(R, 'data', 'oasis_cross-sectional.xlsx'))
    p.add_argument('--selection', default=os.path.join(R, 'data', 'participant_selection.xlsx'))
    p.add_argument('--ids', nargs='*')
    p.add_argument('--out', default=os.path.join(R, 'results'))
    p.add_argument('--grow', type=int, default=0,
                   help='enlarge both boxes by N voxels on every side (sensitivity analysis)')
    a = p.parse_args()
    if a.grow:
        for k, (x0, x1, y0, y1, z0, z1) in list(BOX.items()):
            g = a.grow
            BOX[k] = (x0-g, x1+g, y0-g, y1+g, z0-g, z1+g)
        print(f'Sensitivity run: boxes enlarged by {a.grow} voxels ->', BOX)
    tag = f'_grow{a.grow}' if a.grow else ''
    for sub in ('stl', 'qc'):
        os.makedirs(os.path.join(a.out, sub + tag), exist_ok=True)
    demo = pd.read_excel(a.demographics).set_index('ID')
    groups = {}
    if a.ids:
        ids = a.ids
    else:
        pairs = pd.read_excel(a.selection, sheet_name='Selected_Pairs')
        ids = list(pairs['AD ID']) + list(pairs['Control ID'])
        groups = {**{i: 'AD' for i in pairs['AD ID']}, **{i: 'Control' for i in pairs['Control ID']}}
    rows = [r for r in (run(s, a.data, demo, a.out, groups, tag) for s in ids) if r]
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(a.out, f'perihippocampal_csf_metrics{tag}.csv'), index=False)
    if len(res):
        cols = ['A_csf_pct_eTIV', 'B_csf_pct_eTIV', 'total_csf_pct_eTIV', 'asymmetry_A_minus_B',
                'A_mean_width_mm', 'B_mean_width_mm']
        res.groupby('Group')[cols].agg(['count', 'mean', 'std']).round(4).to_csv(
            os.path.join(a.out, f'group_summary{tag}.csv'))
    print(f'Done: {len(res)} of {len(ids)} sessions processed -> {a.out}')


if __name__ == '__main__':
    main()
