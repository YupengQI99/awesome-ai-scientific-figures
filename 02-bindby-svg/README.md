# 02 — AI + SVG Code

> Best for: **Architecture diagrams, neural network diagrams, concept illustrations, technical roadmaps.**

## Gallery

| CNN Architecture | System Architecture |
|-----------------|-------------------|
| ![cnn](gallery/cnn_architecture.png) | ![sys](gallery/system_architecture.png) |

Raw SVG files in [`examples/`](examples/) — open in browser or Inkscape to edit.

## How It Works

```
You describe the diagram → AI generates SVG code → Open in browser / Inkscape / Illustrator
```

AI outputs raw SVG (Scalable Vector Graphics) markup. You paste it into an `.svg` file and open it directly — no compilation, no dependencies. The result is a vector image that scales infinitely without quality loss.

## When to Use

- Architecture / system design diagrams
- Neural network structure diagrams (CNN, Transformer, etc.)
- Conceptual illustrations for methodology sections
- Technical roadmaps
- You need something **fast** and **visual**, not data-precise

## When NOT to Use

- Data-driven plots with real numbers → Use [01-Python](../01-bindby-python/) instead
- Simple linear flowcharts → Use [03-Mermaid](../03-bindby-mermaid/) instead (more controllable)
- You need pixel-perfect positioning of every element

## Evidence

Widely validated in tech communities:
- [Zhihu — top-rated SVG prompt tutorial](https://zhuanlan.zhihu.com/p/30636097798)
- [Tencent Cloud — Claude architecture diagrams](https://cloud.tencent.com/developer/article/2517392)
- [53AI — "Everything can be SVG"](https://www.53ai.com/news/neirongchuangzuo/2025031797405.html)

Users report: **1 minute generation vs. 15+ minutes manual drawing.**

## Known Limitations

1. **Text overlap** — The most common problem. Elements overlap each other, especially with dense diagrams. ([source](https://www.53ai.com/news/MultimodalLargeModel/2025040486371.html))
2. **Unstable output** — Same prompt can produce very different results across runs. Regenerate and pick the best.
3. **Complex diagrams break** — Beyond ~10 nodes, positioning becomes unreliable.
4. **No precise coordinate control** — Unlike code-based approaches, you can't easily tweak exact x/y positions from a prompt.
5. **Browser compatibility** — Some SVG features render differently across browsers.

## Prompt Templates

### Template 1: Neural Network Architecture

```
Create an SVG diagram of a [MODEL NAME] neural network architecture.

Structure:
- Input layer: [describe shape, e.g., "224x224x3 image"]
- [List each layer with type, dimensions, activation]
- Output layer: [describe]

Style requirements:
- Use distinct colors for each layer type:
  - Convolutional: #4FC3F7
  - Pooling: #81C784
  - Fully connected: #FFB74D
  - Activation: #E57373
- Draw data flow arrows between layers (left to right)
- Label each layer with: layer name, dimensions
- Add small formula annotations for key operations
- Canvas size: 1200x500
- Font: Arial, 11px for labels, 9px for dimensions
- NO overlapping elements — leave adequate spacing between layers
- White background
```

### Template 2: System Architecture

```
Create an SVG system architecture diagram for [SYSTEM NAME].

Components:
- [List all components/modules with brief descriptions]

Connections:
- [Describe data flow between components]

Style requirements:
- Rounded rectangles for components, 10px border radius
- Color scheme: use a professional palette with max 4 colors
- Arrows show data flow direction with labels on arrows
- Group related components with dashed boundary boxes
- Canvas size: 1000x700
- Font: Arial, 12px for component names, 10px for labels
- CRITICAL: No overlapping elements, minimum 20px gap between all elements
- White background with light gray (#f5f5f5) for group boundaries
```

### Template 3: Methodology / Pipeline Overview

```
Create an SVG diagram showing the methodology pipeline for [RESEARCH TOPIC].

Steps (left to right):
1. [Step name] — [brief description]
2. [Step name] — [brief description]
3. [Step name] — [brief description]
...

Style:
- Horizontal flow, left to right
- Each step as a rounded rectangle with icon/symbol above
- Connecting arrows between steps
- Use a gradient color scheme progressing from blue to green
- Canvas: 1200x400
- Clean, minimal, publication-appropriate
- NO text overlap, generous padding inside boxes
```

## Best Practices

### 1. Always include anti-overlap instructions

In every prompt, explicitly state:
- "No overlapping elements"
- "Minimum 20px gap between elements"
- "Text must not extend beyond container boundaries"

### 2. Specify canvas size

Without explicit size, AI will generate arbitrary dimensions. Always include:
```
Canvas size: [width]x[height]
```

### 3. Keep it simple

SVG works best for diagrams with **5-10 nodes**. Beyond that, consider:
- Splitting into multiple diagrams
- Switching to a code-based approach (Mermaid/TikZ)

### 4. Post-edit in Inkscape (free) or Illustrator

The AI-generated SVG is a starting point. For publication:
1. Open in [Inkscape](https://inkscape.org/) (free, open source)
2. Adjust element positions
3. Fix any text overlap
4. Export as PDF for LaTeX or PNG for Word

### 5. Iterate, don't perfect in one shot

Generate 3-5 versions, pick the best one, then refine manually. This is faster than trying to get a perfect result from a single prompt.

## How to Render

| Method | Steps |
|--------|-------|
| **Browser** | Save as `.svg` file, double-click to open |
| **Inkscape** | Free vector editor, full SVG editing capability |
| **Illustrator** | Professional option, File → Open → select .svg |
| **VS Code** | Install "SVG Preview" extension |
| **LaTeX** | `\includesvg{}` with `svg` package, or convert to PDF first |

## Related Resources

- [Inkscape](https://inkscape.org/) — Free, open-source SVG editor
- [SVGOMG](https://svgomg.net/) — Online SVG optimizer (reduce file size)
- [SVG Viewer VS Code Extension](https://marketplace.visualstudio.com/items?itemName=cssho.vscode-svgviewer) — Preview SVG in VS Code
