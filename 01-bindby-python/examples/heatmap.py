"""
AI Scientific Figure Example: Correlation Heatmap
Generated using the prompt template from prompts/heatmap.md
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# === CONFIGURABLE PARAMETERS ===
VARIABLES = ['Attention', 'Memory', 'Reasoning', 'Speed', 'Accuracy']
DATA = np.array([
    [1.00, 0.85, -0.32, 0.67, 0.12],
    [0.85, 1.00, -0.45, 0.72, 0.08],
    [-0.32, -0.45, 1.00, -0.28, 0.55],
    [0.67, 0.72, -0.28, 1.00, 0.33],
    [0.12, 0.08, 0.55, 0.33, 1.00]
])
COLORMAP = 'RdBu_r'
ANNOT_FONTSIZE = 12
LABEL_FONTSIZE = 13
FONT_FAMILY = 'Times New Roman'
FIG_WIDTH, FIG_HEIGHT = 8, 7
DPI = 300
# === END PARAMETERS ===

plt.rcParams['font.family'] = FONT_FAMILY

fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))

# Mask upper triangle
mask = np.triu(np.ones_like(DATA, dtype=bool), k=1)

sns.heatmap(
    DATA,
    mask=mask,
    annot=True,
    fmt='.2f',
    cmap=COLORMAP,
    center=0,
    vmin=-1, vmax=1,
    square=True,
    linewidths=1,
    linecolor='white',
    xticklabels=VARIABLES,
    yticklabels=VARIABLES,
    annot_kws={'size': ANNOT_FONTSIZE},
    cbar_kws={'label': 'Pearson Correlation', 'shrink': 0.8},
    ax=ax
)

ax.tick_params(labelsize=LABEL_FONTSIZE)
ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
ax.set_yticklabels(ax.get_yticklabels(), rotation=0)

plt.title('Feature Correlation Matrix', fontsize=16, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('01-bindby-python/gallery/heatmap.png', dpi=DPI, bbox_inches='tight')
plt.close()
print("Saved: 01-bindby-python/gallery/heatmap.png")
