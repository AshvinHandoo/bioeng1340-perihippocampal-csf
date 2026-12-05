"""
Step 5 - Method figures used in the specific aims page, slides and poster.

  workflow_aims.png            vertical workflow schematic (Specific Aims Figure 1)
  workflow_wide.png            horizontal five-step workflow (poster Figure 2)
  qc_grid_OAS1_0015.png        2 x 3 zoomed QC grid for one participant (needs raw data)
  surfaces_pair12.png          3D CSF surfaces for matched pair 12 (needs results/stl)
  pair12_OAS1_0030_crop.png    cropped ParaView screenshots of matched pair 12
  pair12_OAS1_0184_crop.png      (needs figures/paraview/*_Segmentation.png)

Each figure is skipped with a message if its inputs are missing.

Usage (from the repository root):
    python src/05_make_method_figures.py
"""
import argparse
import glob
import os
import struct

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import scipy.ndimage as nd
from matplotlib.colors import ListedColormap
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIM = (176, 208, 176)
BOX = {'A': (48, 69, 92, 106, 50, 72), 'B': (106, 127, 92, 106, 50, 72)}
NAVY, TEAL, LIGHT, RED_BOX = '#162D3E', '#126E73', '#EAF2F4', '#c8102e'
plt.rcParams['font.family'] = 'DejaVu Sans'


# ---------------------------------------------------------------- screenshots
def crop_paraview(src, dst):
    """Crop a ParaView screenshot to the black image-volume square, then trim
    the same fraction from every image so all crops share one physical scale."""
    a = np.asarray(Image.open(src).convert('RGB')).astype(int)
    blk = a.sum(2) < 30
    lab, n = nd.label(blk)
    k = np.argmax(nd.sum(blk, lab, range(1, n + 1))) + 1
    ys, xs = np.where(lab == k)
    im = Image.open(src).convert('RGB').crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    im = im.resize((1100, 1100), Image.LANCZOS)
    im.crop((88, 110, 1012, 968)).save(dst)


# ------------------------------------------------------------ workflow (aims)
def workflow_aims(out, thumb=None):
    W, H = 3.0, 4.7
    fig = plt.figure(figsize=(W, H), dpi=400)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
    fs = 5.0

    def box(x, y, w, h, t, ec=RED_BOX, fc='white', tc=RED_BOX, bold=True, r=0.06, size=fs):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                    ec=ec, fc=fc, lw=0.9))
        ax.text(x, y, t, ha='center', va='center', fontsize=size, color=tc, weight='bold' if bold else 'normal')

    def pill(x, y, w, h, t):
        box(x, y, w, h, t, ec='#222', fc='#222', tc='white', bold=False, r=h / 2, size=4.4)

    def oval(x, y, w, h, t):
        ax.add_patch(Ellipse((x, y), w, h, ec='#333', fc='white', lw=0.6))
        ax.text(x, y, t, ha='center', va='center', fontsize=3.8)

    def arr(p, q, lab=None):
        ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle='-|>', lw=0.6, color='#333',
                                                         mutation_scale=5, shrinkA=0, shrinkB=0))
        if lab:
            ax.text((p[0] + q[0]) / 2 + 0.04, (p[1] + q[1]) / 2, lab, fontsize=3.7, va='center')

    def line(pts):
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color='#333', lw=0.6)

    cx = 1.95
    ax.text(cx, 4.62, 'OASIS-1 FAST segmentation', ha='center', fontsize=4.3)
    if thumb and os.path.exists(thumb):
        ax.imshow(np.asarray(Image.open(thumb).convert('RGB')), extent=(cx - .34, cx + .34, 3.98, 4.55),
                  zorder=2, aspect='auto')
    arr((cx, 3.98), (cx, 3.78), '.img / .hdr, 1 mm atlas grid')
    box(cx, 3.66, .98, .24, 'Participant Selection')
    oval(.62, 3.66, 1.1, .36, '16 probable AD (CDR ≥ 0.5)\n+ 16 controls (CDR 0),\nmatched by sex and age')
    line([(1.17, 3.66), (cx - .49, 3.66)])
    arr((cx, 3.54), (cx, 3.33))
    box(cx, 3.21, .98, .24, 'Binary CSF Mask')
    ax.text(cx + .52, 3.21, 'label 1 = CSF', fontsize=3.7, va='center', style='italic')
    arr((cx, 3.09), (cx, 2.88))
    box(cx, 2.76, .98, .24, 'Fixed Box per Side')
    oval(.62, 2.76, 1.1, .36, '22 × 15 × 23 voxels;\nhippocampal body slab;\nside B mirrors side A')
    line([(1.17, 2.76), (cx - .49, 2.76)])
    line([(cx, 2.64), (cx, 2.52), (.85, 2.52)]); arr((.85, 2.52), (.85, 2.38))
    line([(cx, 2.52), (2.45, 2.52)]); arr((2.45, 2.52), (2.45, 2.38))
    box(.85, 2.25, .98, .26, '3D Surface\nReconstruction')
    ax.text(.85, 2.06, 'Contour 0.5 → .stl', fontsize=3.7, ha='center', style='italic')
    box(2.45, 2.25, .98, .26, 'Volume\nQuantification')
    oval(2.45, 1.83, 1.05, .34, 'voxels ÷ ASF ÷ eTIV;\nsides A + B; asymmetry')
    line([(2.45, 2.12), (2.45, 2.0)])
    oval(.85, 1.66, 1.2, .3, 'surface area; width ≈ 2V / A')
    arr((.85, 1.99), (.85, 1.81))
    arr((.85, 1.51), (.85, 1.33)); pill(.85, 1.23, .98, .18, 'Shape metrics')
    arr((2.45, 1.66), (2.45, 1.33)); pill(2.45, 1.23, .98, .18, 'CSF % of eTIV')
    line([(.85, 1.14), (.85, 1.02), (2.45, 1.02), (2.45, 1.14)]); arr((cx, 1.02), (cx, .88))
    box(cx, .76, 1.15, .24, 'Paired Statistics')
    ax.text(cx - .62, .76, 't-test, Wilcoxon,\nBonferroni', fontsize=3.6, va='center', ha='right', style='italic')
    ax.text(cx + .62, .76, 'sensitivity:\nboxes +2 voxels', fontsize=3.6, va='center', ha='left', style='italic')
    arr((cx, .64), (cx, .47))
    box(cx, .33, 1.3, .26, 'Perihippocampal CSF\nDifferences in AD', fc='#9fc5e8', size=4.6)
    fig.savefig(out, dpi=400)
    plt.close(fig)


# ------------------------------------------------------------ workflow (wide)
def workflow_wide(out):
    W, H = 10.9, 3.3
    fig = plt.figure(figsize=(W, H), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
    steps = [('1  Select', 'OASIS-1, ages 65–85\n16 probable AD\n+ 16 matched controls'),
             ('2  CSF mask', 'FSL FAST labels\nlabel 1 → binary mask\n1 mm atlas grid'),
             ('3  Fixed boxes', '22 × 15 × 23 voxels\nper side; B mirrors A\nsame for all 32'),
             ('4  Measure', 'voxels ÷ ASF ÷ eTIV\nsurface → width 2V/A\nasymmetry (A−B)/mean'),
             ('5  Compare', 'paired t + Wilcoxon\nBonferroni (5 tests)\nrerun: boxes +2 voxels')]
    bw, gap, x = 1.86, 0.34, 0.1
    for i, (h, b) in enumerate(steps):
        ax.add_patch(FancyBboxPatch((x, .35), bw, 2.6, boxstyle='round,pad=0,rounding_size=0.08', fc=LIGHT, ec=TEAL, lw=2))
        ax.add_patch(FancyBboxPatch((x, 2.3), bw, .65, boxstyle='round,pad=0,rounding_size=0.08', fc=TEAL, ec=TEAL, lw=2))
        ax.text(x + bw / 2, 2.62, h, ha='center', va='center', color='white', fontsize=15, weight='bold')
        ax.text(x + bw / 2, 1.3, b, ha='center', va='center', color=NAVY, fontsize=10.8, linespacing=1.5)
        if i < len(steps) - 1:
            ax.annotate('', xy=(x + bw + gap - .05, 1.65), xytext=(x + bw + .05, 1.65),
                        arrowprops=dict(arrowstyle='-|>', lw=2.2, color=NAVY, mutation_scale=18))
        x += bw + gap
    fig.savefig(out, dpi=300, facecolor='white')
    plt.close(fig)


# ------------------------------------------------------------------- QC grid
def find(raw, sid, pattern):
    hits = sorted(glob.glob(os.path.join(raw, '**', f'{sid}{pattern}'), recursive=True))
    return hits[0] if hits else None


def qc_grid(raw, sid, out):
    fseg = find(raw, sid, '_mpr_n*_anon_111_t88_masked_gfc_fseg.img')
    t1p = find(raw, sid, '_mpr_n*_anon_111_t88_masked_gfc.img')
    if not (fseg and t1p):
        print(f'  skipped QC grid: raw files for {sid} not found under {raw}')
        return
    T = np.fromfile(t1p, '>i2').reshape(DIM, order='F').astype(float)
    C = np.fromfile(fseg, np.uint8).reshape(DIM, order='F') == 1
    vmax = np.percentile(T[T > 0], 99)
    fig, axs = plt.subplots(2, 3, figsize=(6.4, 4.35), dpi=250)
    for r, (side, col) in enumerate((('A', '#C0392B'), ('B', '#2C6FBB'))):
        x0, x1, y0, y1, z0, z1 = BOX[side]
        mx0, mx1, mz0, mz1 = x0 - 4, x1 + 5, z0 - 4, z1 + 5
        ext = (mx0 - .5, mx1 - .5, mz0 - .5, mz1 - .5)
        k = np.zeros(DIM, bool); k[x0:x1 + 1, y0:y1 + 1, z0:z1 + 1] = True
        for c, y in enumerate((94, 99, 104)):
            a = axs[r, c]
            a.imshow(T[mx0:mx1, y, mz0:mz1].T, origin='lower', cmap='gray', vmin=0, vmax=vmax, extent=ext,
                     interpolation='nearest')
            mm = (C & k)[mx0:mx1, y, mz0:mz1].T
            a.imshow(np.ma.masked_where(~mm, np.ones(mm.shape)), origin='lower', cmap=ListedColormap([col]),
                     alpha=.7, extent=ext, interpolation='nearest')
            a.add_patch(Rectangle((x0 - .5, z0 - .5), x1 - x0 + 1, z1 - z0 + 1, fill=False, ec='#F2C200',
                                  ls='--', lw=1.4))
            a.set_xticks([]); a.set_yticks([])
            for sp in a.spines.values():
                sp.set_visible(False)
            if r == 0:
                a.set_title(f'y = {y}', fontsize=11)
            if c == 0:
                a.set_ylabel(f'Side {side}', fontsize=12, color=col, fontweight='bold')
    fig.tight_layout(pad=.4, w_pad=.3, h_pad=.5)
    fig.savefig(out, facecolor='white')
    plt.close(fig)


# --------------------------------------------------------------- 3D surfaces
def read_stl(fn):
    b = open(fn, 'rb').read()
    n = struct.unpack('<I', b[80:84])[0]
    a = np.frombuffer(b[84:84 + n * 50], dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]))
    return a['v'].astype(float)


def surfaces(stl_dir, out, control='OAS1_0030_MR1', ad='OAS1_0184_MR1'):
    files = {(s, sd): os.path.join(stl_dir, f'{s}_perihippocampal_csf_{sd}.stl') for s in (control, ad) for sd in 'AB'}
    if not all(os.path.exists(f) for f in files.values()):
        print(f'  skipped 3D surfaces: STL files not found in {stl_dir}')
        return
    fig = plt.figure(figsize=(10.9, 3.6), dpi=250)
    panels = [(control, 'A', 'Control · side A', TEAL), (control, 'B', 'Control · side B', TEAL),
              (ad, 'A', 'AD · side A', '#C8961E'), (ad, 'B', 'AD · side B', '#C8961E')]
    L = np.array([.3, -.8, .5]); L /= np.linalg.norm(L)
    for k, (sid, side, title, col) in enumerate(panels):
        tri = read_stl(files[(sid, side)])
        ax = fig.add_axes([k * .25, .02, .25, .86], projection='3d')
        nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12
        shade = .4 + .6 * np.abs(nn @ L)
        fc = np.clip(np.array(matplotlib.colors.to_rgb(col))[None] * shade[:, None] * 1.1, 0, 1)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=fc, edgecolor='none'))
        x0 = BOX[side][0]
        ax.set_xlim(x0 - 1, x0 + 22); ax.set_ylim(91, 107); ax.set_zlim(49, 73)
        ax.set_box_aspect((23, 16, 24), zoom=1.15)
        ax.set_proj_type('ortho'); ax.view_init(elev=8, azim=-90); ax.axis('off')
        fig.text(k * .25 + .125, .92, title, ha='center', fontsize=13, weight='bold', color=col)
    fig.savefig(out, facecolor='white')
    plt.close(fig)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--raw', default=os.path.join(ROOT, 'data', 'raw'))
    p.add_argument('--stl', default=os.path.join(ROOT, 'results', 'stl'))
    p.add_argument('--screens', default=os.path.join(ROOT, 'figures', 'paraview'))
    p.add_argument('--out', default=os.path.join(ROOT, 'figures'))
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)

    thumb = None
    for sid in ('0030', '0184'):
        src = os.path.join(a.screens, f'{sid}_Segmentation.png')
        if os.path.exists(src):
            dst = os.path.join(a.out, f'pair12_OAS1_{sid}_crop.png')
            crop_paraview(src, dst)
            thumb = thumb or dst
        else:
            print(f'  skipped crop: {src} not found')
    workflow_aims(os.path.join(a.out, 'workflow_aims.png'), thumb)
    workflow_wide(os.path.join(a.out, 'workflow_wide.png'))
    qc_grid(a.raw, 'OAS1_0015_MR1', os.path.join(a.out, 'qc_grid_OAS1_0015.png'))
    surfaces(a.stl, os.path.join(a.out, 'surfaces_pair12.png'))
    print('Method figures written to', a.out)


if __name__ == '__main__':
    main()
