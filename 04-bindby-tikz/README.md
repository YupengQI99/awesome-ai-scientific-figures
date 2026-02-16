# 04 — AI + TikZ / LaTeX Code

> Best for: **Math figures, geometry diagrams, publication-grade paper-embedded figures.** The gold standard for LaTeX users.

## Gallery

![tikz neural network](gallery/neural_network.png)

*CNN Classification Network — compiled from [`examples/neural_network.tex`](examples/neural_network.tex)*

## How It Works

```
You describe the figure → AI generates TikZ code → Compile with LaTeX → Get PDF/figure
```

TikZ (part of the PGF package) is LaTeX's native drawing system. Figures compile directly inside your `.tex` document — no external image files needed. The output is **perfectly integrated** with your paper's typography.

## When to Use

- You write papers in LaTeX
- Math / geometry / algorithm visualizations
- Neural network architecture diagrams for ML papers
- Any figure that must match your paper's font and style exactly
- You need **maximum precision and control**

## When NOT to Use

- You don't use LaTeX → Use [02-SVG](../02-bindby-svg/) or [01-Python](../01-bindby-python/) instead
- You need a quick draft in minutes → Use [03-Mermaid](../03-bindby-mermaid/)
- Data-driven statistical plots → Use [01-Python](../01-bindby-python/) (matplotlib is better for data)

## Evidence

**[DeTikZify (NeurIPS 2024 Spotlight)](https://arxiv.org/abs/2405.15306)**:
- Dedicated model trained on **360,000 human-created TikZ programs**
- Outperforms Claude 3 and GPT-4V on TikZ generation tasks
- Supports **sketch-to-TikZ** (hand-drawn → code)
- v2.5 uses reinforcement learning from self-feedback (RLSF)

**Additional resources**:
- [nntikz](https://github.com/fraserlove/nntikz) — Open-source TikZ neural network diagram collection
- [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) — LaTeX code for neural network diagrams (3.5k+ stars)
- [awesome-tikz](https://github.com/xiaohanyu/awesome-tikz) — Curated TikZ resource list

## Known Limitations

1. **Steep learning curve** — TikZ syntax is complex. AI helps, but debugging requires LaTeX knowledge.
2. **Compilation required** — Unlike SVG or Mermaid, you need a LaTeX environment to see results.
3. **Multi-turn refinement needed** — Simple figures work well first try. Complex diagrams often need 2-4 rounds of conversation with AI.
4. **AI may generate non-compiling code** — Always try compiling. Common issues: missing packages, undefined commands.

## Prompt Templates

### Template 1: Neural Network Architecture

```
Generate TikZ/LaTeX code for a [MODEL TYPE] neural network architecture diagram.

Structure:
- Input: [describe]
- Layer 1: [type, dimensions]
- Layer 2: [type, dimensions]
- ...
- Output: [describe]

Requirements:
- Left-to-right data flow
- Each layer as a colored rectangle with height proportional to dimension
- Color scheme: input (blue), conv layers (orange), FC layers (green), output (red)
- Label each layer: name on top, dimensions below
- Arrows connecting consecutive layers
- Use \tikzstyle for reusable styles
- Include all necessary \usepackage declarations
- The code must compile standalone with pdflatex

Provide the complete .tex file including \documentclass, preamble, and \begin{document}.
```

### Template 2: Algorithm Flowchart

```
Generate TikZ/LaTeX code for a flowchart of the following algorithm:

Algorithm:
1. [Step] — [description]
2. [Decision] — if yes: [step], if no: [step]
3. [Step] — [description]
...

Requirements:
- Use TikZ `shapes.geometric` library for diamonds (decisions)
- Rectangles with rounded corners for process steps
- Arrows with labels for yes/no branches
- Clean, professional style suitable for a journal paper
- Consistent spacing between nodes
- Include all \usetikzlibrary declarations
- Standalone compilable .tex file
```

### Template 3: Mathematical / Geometric Diagram

```
Generate TikZ/LaTeX code for the following geometric diagram:

Description:
[Describe the mathematical/geometric figure in detail]

Requirements:
- Use precise coordinates
- Label all important points, angles, and distances
- Use mathematical notation ($\theta$, $\alpha$, etc.)
- Dashed lines for auxiliary/construction lines
- Solid lines for the main figure
- Include dimension annotations where appropriate
- Standalone compilable .tex file
```

## Best Practices

### 1. Start from templates, don't generate from scratch

AI works much better when modifying existing TikZ code than creating from zero. Use:
- [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) for neural network diagrams
- [nntikz](https://github.com/fraserlove/nntikz) for deep learning concept diagrams
- [tikz.net](https://tikz.net/) for examples of almost any diagram type

Feed the template to AI and say: "Modify this TikZ code to show [your specific architecture]."

### 2. Ask for standalone compilable files

Always include in your prompt:
```
Provide a complete standalone .tex file that compiles with pdflatex.
Include all necessary \usepackage and \usetikzlibrary declarations.
```

### 3. Use DeTikZify for sketch-to-TikZ

If you have a hand-drawn sketch or a screenshot of the figure you want:
1. Go to [DeTikZify Hugging Face Space](https://huggingface.co/spaces/nllg/DeTikZify)
2. Upload your sketch/image
3. Get compilable TikZ code

### 4. Compile incrementally

Build complex figures step by step:
1. Get the basic structure right first
2. Add labels and annotations
3. Add colors and styling
4. Fine-tune spacing

## Rendering Tools

| Tool | Use Case |
|------|---------|
| **[Overleaf](https://www.overleaf.com/)** | Online LaTeX editor, instant preview, no local setup |
| **pdflatex** | Local compilation, standard LaTeX workflow |
| **[TikZiT](https://tikzit.github.io/)** | Lightweight visual TikZ editor |
| **[DeTikZify](https://huggingface.co/spaces/nllg/DeTikZify)** | Image/sketch → TikZ conversion |

## Related Resources

- [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) — LaTeX neural network diagrams
- [nntikz](https://github.com/fraserlove/nntikz) — TikZ neural network collection
- [awesome-tikz](https://github.com/xiaohanyu/awesome-tikz) — Curated TikZ resources
- [tikz.net](https://tikz.net/) — TikZ examples gallery
- [DeTikZify](https://github.com/potamides/DeTikZify) — AI model for TikZ generation
- [Mermaid to TikZ Converter](https://www.underleaf.ai/tools/mermaid-to-latex) — Convert Mermaid diagrams to TikZ
