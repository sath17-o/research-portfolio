"""Render Figure 2 from the archived point estimates and conditional paired-image
bootstrap intervals. Run with Python, NumPy and Matplotlib. This reconstruction
uses the summary table; it does not recompute the intervals from predictions.
"""

from __future__ import annotations
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

DIR = Path(__file__).resolve().parent
DATA = DIR / 'figure2_data.csv'

ORDER = [('SG2', 'clean'), ('SG2', 'jpeg_q30'),
         ('SG2', 'gaussian_sigma30'), ('SG2', 'motion_k9_angle45'),
         ('SG3', 'clean'), ('SG3', 'jpeg_q30'),
         ('SG3', 'gaussian_sigma30'), ('SG3', 'motion_k9_angle45'),
         ('SD15', 'clean'), ('SD15', 'jpeg_q30'),
         ('SD15', 'gaussian_sigma30'), ('SD15', 'motion_k9_angle45')]
NAMES = {'SG2': 'StyleGAN2', 'SG3': 'StyleGAN3-T',
         'SD15': 'Stable Diffusion v1.5'}
CONDITIONS = {'clean': 'clean', 'jpeg_q30': 'JPEG quality 30',
              'gaussian_sigma30': 'Gaussian noise',
              'motion_k9_angle45': 'motion blur'}

with DATA.open(newline='', encoding='utf-8') as f:
    records = {(r['domain'], r['condition']): r for r in csv.DictReader(f)}
assert set(records) == set(ORDER), 'Data mismatch: expected exactly 12 conditions'

rows = [records[k] for k in ORDER]
x = np.asarray([float(r['point_delta_auc']) for r in rows])
lo = np.asarray([float(r['ci95_low']) for r in rows])
hi = np.asarray([float(r['ci95_high']) for r in rows])
assert (lo <= x).all() and (x <= hi).all(), 'Invalid confidence interval'
y = np.arange(11, -1, -1)
labels = [f'{NAMES[a]}  {CONDITIONS[b]}' for a, b in ORDER]

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'Tinos', 'Liberation Serif'],
    'font.size': 8.4,
    'axes.unicode_minus': False,
    'savefig.facecolor': 'white',
})
# Same native resolution as the original embedded PNG: 2764 x 1226 at 400 dpi.
fig = plt.figure(figsize=(6.91, 3.065), dpi=400, facecolor='white')
ax = fig.add_axes([0.285, 0.145, 0.704, 0.834])
ax.set_xlim(-0.030, 0.106)
ax.set_ylim(-0.60, 11.98)
ax.set_axisbelow(True)
ax.grid(axis='x', color='0.89', linewidth=0.5)
ax.axvline(0, color='0.22', linestyle='--', linewidth=0.9)
for boundary in (7.5, 3.5):
    ax.axhline(boundary, color='0.75', linewidth=0.75)

ax.errorbar(x, y, xerr=[x-lo, hi-x], fmt='o', color='0.12',
            markersize=3.8, elinewidth=0.95, capsize=2.15, capthick=0.95,
            linestyle='none', zorder=3)
ax.set_yticks(y, labels)
ax.tick_params(axis='y', length=0, pad=5, labelsize=8.2)
ax.set_xticks(np.arange(-0.02, 0.1001, 0.02))
ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter('%.2f'))
ax.tick_params(axis='x', width=0.85, length=4, labelsize=8.3)
for side in ('left', 'top', 'right'):
    ax.spines[side].set_visible(False)
ax.spines['bottom'].set_linewidth(0.85)

ax.text(-0.016, 11.62, 'Favors scheduled', ha='center', va='bottom', fontsize=8.3)
ax.text(0.094, 11.62, 'Favors uniform', ha='center', va='bottom', fontsize=8.3)
ax.set_xlabel('Difference in area under the receiver operating characteristic curve',
              fontsize=8.4, labelpad=4)

png_path = DIR / 'Figure2_Stable_Diffusion_v1.5.png'
pdf_path = DIR / 'Figure2_Stable_Diffusion_v1.5.pdf'
fig.savefig(png_path, dpi=400)
fig.savefig(pdf_path)
plt.close(fig)
print(f'Wrote {png_path} and {pdf_path}')
