# 01 — AI + Python Code (matplotlib / seaborn / plotly)

> Best for: **Statistical data plots** — bar charts, heatmaps, boxplots, scatter plots, violin plots, line charts, and more.

## Gallery

| Heatmap | Bar Chart | Violin Plot | Radar Chart |
|---------|-----------|-------------|-------------|
| ![heatmap](gallery/heatmap.png) | ![bar](gallery/bar_chart.png) | ![violin](gallery/violin_plot.png) | ![radar](gallery/radar_chart.png) |

All generated using the prompt templates below. Source code in [`examples/`](examples/).

## How It Works

```
You describe the figure → AI generates Python code → You run the code → Get the figure
```

This is the most **controllable** combination. You get actual source code that you can inspect, modify, and re-run. The data stays exact because it lives in the code, not in a visual rendering.

## When to Use

- You have **real numerical data** to visualize
- You need **precise control** over axes, labels, colors, legends
- You want **reproducible** figures (same code = same output)
- Target journals require specific formats (DPI, font size, vector PDF)

## When NOT to Use

- Conceptual diagrams with no real data → Use [02-SVG](../02-bindby-svg/) instead
- Simple flowcharts → Use [03-Mermaid](../03-bindby-mermaid/) instead
- You have zero Python experience and no time to learn

## Evidence

**[MatPlotAgent (ACL 2024)](https://arxiv.org/abs/2402.11453)** — Tsinghua University benchmark:

| Method | Score (/100) |
|--------|-------------|
| GPT-4 direct generation | 48.86 |
| GPT-4 + MatPlotAgent (iterative debugging) | 72.62 |
| GPT-4 + MatPlotAgent + visual feedback | **75.14** |

Key takeaway: **AI gets ~50% right on the first try. With iterative refinement, it reaches ~75%.** Always expect to make adjustments.

## Known Limitations

1. **Numerical hallucination** — Bar heights may not match scale, data points can shift. Always verify data accuracy after generation. ([source](https://help.apiyi.com/en/nano-banana-pro-statistical-chart-guide-en.html))
2. **Label overlap** — Complex subplots frequently have overlapping labels. Use `plt.tight_layout()` or manual `bbox_to_anchor` fixes.
3. **Style inconsistency** — AI may use different color schemes across figures. Explicitly specify your color palette in every prompt.
4. **Complex layouts break** — Multi-panel figures with shared axes often come out wrong. Generate panels separately and combine.

## Prompt Templates

### Template 1: Basic Statistical Plot

```
Generate Python code using matplotlib to create a [CHART TYPE] with the following specifications:

Data:
- [describe your data or paste CSV]

Requirements:
- Figure size: (10, 6), DPI: 300
- Font: Times New Roman, size 12
- X-axis label: [label] (with units)
- Y-axis label: [label] (with units)
- Color palette: ['#2196F3', '#FF5722', '#4CAF50', '#FF9800']
- Include error bars if applicable
- Include legend in upper right
- Save as both PDF (vector) and PNG (300 DPI)

Style:
- Clean, publication-ready
- Remove top and right spines
- Grid: light gray, dashed, alpha=0.3

Put all configurable parameters (colors, fonts, sizes, data) at the top of the code as variables so I can easily modify them.
```

### Template 2: Heatmap

```
Generate Python code using seaborn to create a correlation heatmap:

Data:
- [describe your data matrix or paste it]

Requirements:
- Figure size: (8, 8), DPI: 300
- Colormap: 'RdBu_r' (diverging, centered at 0)
- Annotate each cell with the value (2 decimal places)
- Font size for annotations: 9
- Font size for axis labels: 12
- Mask the upper triangle (show only lower triangle)
- Add colorbar with label: "Correlation Coefficient"
- Save as PDF and PNG

Put all configurable parameters at the top of the code.
```

### Template 3: Multi-panel Comparison

```
Generate Python code using matplotlib to create a 2x2 subplot figure:

Panel (a): [describe plot type and data]
Panel (b): [describe plot type and data]
Panel (c): [describe plot type and data]
Panel (d): [describe plot type and data]

Requirements:
- Overall figure size: (12, 10), DPI: 300
- Shared x-axis where applicable
- Label each panel (a), (b), (c), (d) in upper-left corner, bold
- Consistent color scheme across all panels
- Tight layout with minimal whitespace
- Single shared legend at the bottom if categories are the same
- Font: Times New Roman, 11pt
- Save as PDF

IMPORTANT: Put all data and style parameters at the top as variables.
```

## Best Practices

### 1. Always separate data from styling

Ask AI to put all parameters at the top:
```python
# === CONFIGURABLE PARAMETERS ===
COLORS = ['#2196F3', '#FF5722', '#4CAF50']
FONT_SIZE = 12
FONT_FAMILY = 'Times New Roman'
FIG_WIDTH, FIG_HEIGHT = 10, 6
DPI = 300
# === END PARAMETERS ===
```

This makes post-editing trivial.

### 2. Use SciencePlots for instant journal-ready styling

```python
import scienceplots
plt.style.use(['science', 'ieee'])  # or 'nature', 'grid'
```

[SciencePlots on GitHub](https://github.com/garrettj403/SciencePlots) — Matplotlib styles matching Nature, IEEE, Science journal formats.

### 3. Always verify numerical accuracy

After generation, manually check:
- Do bar heights / data points match your actual data?
- Are axis scales correct?
- Do legend labels match the data series?

### 4. Generate panels separately for complex figures

Instead of asking for a complex 2x3 subplot in one shot, generate each panel individually, verify each, then combine with a simple layout script.

## Rendering Tools

| Tool | Use Case |
|------|---------|
| **matplotlib** | Static 2D plots, most common |
| **seaborn** | Statistical plots (built on matplotlib), better defaults |
| **plotly** | Interactive plots, good for exploration (not for papers) |
| **SciencePlots** | Journal-specific styling on top of matplotlib |

## Related Resources

- [SciencePlots](https://github.com/garrettj403/SciencePlots) — Journal-ready matplotlib styles
- [matplotlib_for_papers](https://github.com/jbmouret/matplotlib_for_papers) — Publication-quality figure tutorial
- [MatPlotAgent](https://github.com/thunlp/MatPlotAgent) — LLM agent for scientific visualization
- [PlotAI](https://github.com/mljar/plotai) — ChatGPT-powered plot generation in notebooks
