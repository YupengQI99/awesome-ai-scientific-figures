# Heatmap — Correlation Matrix

## Prompt

```
Generate Python code using seaborn and matplotlib to create a correlation heatmap.

Data: Use the following correlation matrix (or replace with your own):
variables = ['Var_A', 'Var_B', 'Var_C', 'Var_D', 'Var_E']
data = [
    [1.00, 0.85, -0.32, 0.67, 0.12],
    [0.85, 1.00, -0.45, 0.72, 0.08],
    [-0.32, -0.45, 1.00, -0.28, 0.55],
    [0.67, 0.72, -0.28, 1.00, 0.33],
    [0.12, 0.08, 0.55, 0.33, 1.00]
]

Requirements:
- Figure size: (8, 7), DPI: 300
- Colormap: 'RdBu_r' (diverging, centered at 0)
- Annotate each cell with value (2 decimal places), font size 11
- Mask upper triangle (show lower triangle only)
- Axis label font: Times New Roman, size 12
- Add colorbar with label "Pearson Correlation"
- Remove top/right spines
- Tight layout
- Save as 'heatmap.pdf' and 'heatmap.png'

Put ALL configurable parameters (colors, fonts, sizes, data) at the top of the code as named variables.
```

## Expected Output

A lower-triangle correlation heatmap with diverging red-blue color scheme, annotated values, and clean publication styling.

## Notes

- Swap the data matrix with your actual correlation data
- For large matrices (>10 variables), reduce annotation font size to 8
- `mask_upper=True` keeps the figure clean — full matrices look redundant
