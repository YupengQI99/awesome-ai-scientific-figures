# Bar Chart with Error Bars

## Prompt

```
Generate Python code using matplotlib to create a grouped bar chart with error bars.

Data:
- Categories: ['Method A', 'Method B', 'Method C', 'Ours']
- Metric 1 (Accuracy):  [0.82, 0.85, 0.87, 0.93]
- Metric 1 std:         [0.03, 0.02, 0.04, 0.01]
- Metric 2 (F1-Score):  [0.79, 0.83, 0.84, 0.91]
- Metric 2 std:         [0.04, 0.03, 0.03, 0.02]

Requirements:
- Figure size: (10, 6), DPI: 300
- Font: Times New Roman, 12pt
- Colors: use a professional 4-color palette, highlight "Ours" with a distinct color
- Error bars: black, capsize=4
- X-axis: method names, rotated 0 degrees
- Y-axis: "Score" with range [0.5, 1.0]
- Legend: upper left, no frame
- Grid: horizontal only, light gray, dashed, alpha=0.3
- Remove top and right spines
- Add value labels on top of each bar
- Save as 'bar_comparison.pdf' and 'bar_comparison.png'

Put ALL configurable parameters at the top of the code.
```

## Expected Output

A grouped bar chart comparing 4 methods across 2 metrics, with error bars and the proposed method visually highlighted.

## Notes

- Replace data with your actual experimental results
- For >4 methods or >3 metrics, increase figure width
- "Ours" highlighting trick: use a saturated color while others use muted tones
