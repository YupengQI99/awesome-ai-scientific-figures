"""
AI Scientific Figure Example: Grouped Bar Chart with Error Bars
Generated using the prompt template from prompts/bar-chart-with-error-bars.md
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# === CONFIGURABLE PARAMETERS ===
METHODS = ['Method A', 'Method B', 'Method C', 'Ours']
ACCURACY =     [0.82, 0.85, 0.87, 0.93]
ACCURACY_STD = [0.03, 0.02, 0.04, 0.01]
F1_SCORE =     [0.79, 0.83, 0.84, 0.91]
F1_STD =       [0.04, 0.03, 0.03, 0.02]

COLORS_NORMAL = ['#90CAF9', '#90CAF9', '#90CAF9', '#1565C0']
COLORS_F1 =     ['#FFCC80', '#FFCC80', '#FFCC80', '#E65100']
BAR_WIDTH = 0.3
FONT_FAMILY = 'Times New Roman'
FONT_SIZE = 12
FIG_WIDTH, FIG_HEIGHT = 10, 6
DPI = 300
Y_MIN, Y_MAX = 0.55, 1.02
# === END PARAMETERS ===

plt.rcParams['font.family'] = FONT_FAMILY
plt.rcParams['font.size'] = FONT_SIZE

fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))

x = np.arange(len(METHODS))

bars1 = ax.bar(x - BAR_WIDTH/2, ACCURACY, BAR_WIDTH,
               yerr=ACCURACY_STD, capsize=4, color=COLORS_NORMAL,
               edgecolor='#333333', linewidth=0.8, label='Accuracy', zorder=3)

bars2 = ax.bar(x + BAR_WIDTH/2, F1_SCORE, BAR_WIDTH,
               yerr=F1_STD, capsize=4, color=COLORS_F1,
               edgecolor='#333333', linewidth=0.8, label='F1-Score', zorder=3)

# Value labels on top
for bar_group in [bars1, bars2]:
    for bar in bar_group:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2., height + 0.02,
                f'{height:.2f}', ha='center', va='bottom', fontsize=10)

ax.set_xlabel('Method', fontsize=FONT_SIZE + 1, fontweight='bold')
ax.set_ylabel('Score', fontsize=FONT_SIZE + 1, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(METHODS)
ax.set_ylim(Y_MIN, Y_MAX)
ax.legend(frameon=False, fontsize=FONT_SIZE)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.yaxis.grid(True, linestyle='--', alpha=0.3, color='gray', zorder=0)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig('01-bindby-python/gallery/bar_chart.png', dpi=DPI, bbox_inches='tight')
plt.close()
print("Saved: 01-bindby-python/gallery/bar_chart.png")
