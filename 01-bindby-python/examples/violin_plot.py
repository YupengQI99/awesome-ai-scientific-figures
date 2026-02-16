"""
AI Scientific Figure Example: Violin Plot with Box Plot Overlay
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# === CONFIGURABLE PARAMETERS ===
GROUPS = ['Control', 'Treatment A', 'Treatment B', 'Treatment C']
N_SAMPLES = 200
SEED = 42
COLORS = ['#90CAF9', '#A5D6A7', '#FFCC80', '#EF9A9A']
FONT_FAMILY = 'Times New Roman'
FONT_SIZE = 12
FIG_WIDTH, FIG_HEIGHT = 10, 6
DPI = 300
# === END PARAMETERS ===

np.random.seed(SEED)

data = pd.DataFrame({
    'Group': np.repeat(GROUPS, N_SAMPLES),
    'Value': np.concatenate([
        np.random.normal(50, 10, N_SAMPLES),
        np.random.normal(55, 12, N_SAMPLES),
        np.random.normal(62, 8, N_SAMPLES),
        np.random.normal(58, 15, N_SAMPLES),
    ])
})

plt.rcParams['font.family'] = FONT_FAMILY
plt.rcParams['font.size'] = FONT_SIZE

fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))

parts = ax.violinplot(
    [data[data['Group'] == g]['Value'].values for g in GROUPS],
    positions=range(len(GROUPS)),
    showmeans=False, showmedians=False, showextrema=False
)

for i, pc in enumerate(parts['bodies']):
    pc.set_facecolor(COLORS[i])
    pc.set_edgecolor('#333333')
    pc.set_linewidth(1)
    pc.set_alpha(0.7)

# Overlay box plot
bp = ax.boxplot(
    [data[data['Group'] == g]['Value'].values for g in GROUPS],
    positions=range(len(GROUPS)),
    widths=0.15, patch_artist=True,
    boxprops=dict(facecolor='white', edgecolor='#333333', linewidth=1.2),
    medianprops=dict(color='#D32F2F', linewidth=2),
    whiskerprops=dict(color='#333333', linewidth=1),
    capprops=dict(color='#333333', linewidth=1),
    flierprops=dict(marker='o', markerfacecolor='#999999', markersize=3, alpha=0.5),
    zorder=3
)

ax.set_xticks(range(len(GROUPS)))
ax.set_xticklabels(GROUPS)
ax.set_xlabel('Group', fontsize=FONT_SIZE + 1, fontweight='bold')
ax.set_ylabel('Measurement Value', fontsize=FONT_SIZE + 1, fontweight='bold')
ax.set_title('Distribution Comparison Across Groups', fontsize=14, fontweight='bold', pad=12)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.yaxis.grid(True, linestyle='--', alpha=0.3, color='gray')
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig('01-bindby-python/gallery/violin_plot.png', dpi=DPI, bbox_inches='tight')
plt.close()
print("Saved: 01-bindby-python/gallery/violin_plot.png")
