"""
AI Scientific Figure Example: Radar / Spider Chart for Model Comparison
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# === CONFIGURABLE PARAMETERS ===
CATEGORIES = ['Accuracy', 'Speed', 'Memory\nEfficiency', 'Robustness', 'Interpretability', 'Scalability']
METHOD_A = [0.85, 0.70, 0.65, 0.80, 0.90, 0.60]
METHOD_B = [0.78, 0.88, 0.82, 0.72, 0.65, 0.85]
OURS =     [0.92, 0.82, 0.78, 0.88, 0.85, 0.80]
COLORS = {'Method A': '#64B5F6', 'Method B': '#FFB74D', 'Ours': '#E53935'}
FONT_FAMILY = 'Times New Roman'
FONT_SIZE = 12
FIG_SIZE = 8
DPI = 300
# === END PARAMETERS ===

plt.rcParams['font.family'] = FONT_FAMILY
plt.rcParams['font.size'] = FONT_SIZE

N = len(CATEGORIES)
angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(FIG_SIZE, FIG_SIZE), subplot_kw=dict(polar=True))

for label, values, color in [('Method A', METHOD_A, COLORS['Method A']),
                               ('Method B', METHOD_B, COLORS['Method B']),
                               ('Ours', OURS, COLORS['Ours'])]:
    vals = values + values[:1]
    lw = 3 if label == 'Ours' else 1.8
    ax.plot(angles, vals, 'o-', linewidth=lw, label=label, color=color, markersize=6)
    ax.fill(angles, vals, alpha=0.08 if label != 'Ours' else 0.15, color=color)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(CATEGORIES, fontsize=FONT_SIZE)
ax.set_ylim(0, 1.0)
ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_yticklabels(['0.2', '0.4', '0.6', '0.8', '1.0'], fontsize=9, color='gray')
ax.spines['polar'].set_color('#CCCCCC')
ax.grid(color='#E0E0E0', linewidth=0.5)

ax.legend(loc='upper right', bbox_to_anchor=(1.25, 1.1), frameon=True,
          fancybox=True, shadow=False, fontsize=FONT_SIZE)

plt.title('Multi-Metric Model Comparison', fontsize=14, fontweight='bold', pad=25)
plt.tight_layout()
plt.savefig('01-bindby-python/gallery/radar_chart.png', dpi=DPI, bbox_inches='tight')
plt.close()
print("Saved: 01-bindby-python/gallery/radar_chart.png")
