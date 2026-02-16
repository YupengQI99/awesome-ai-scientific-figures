# AI Scientific Figure Best Practices

> It doesn't matter which AI you use. What matters is the **output format** AI generates and the **tool** that renders it.

## What is this?

Research papers need figures: flowcharts, architecture diagrams, statistical plots, neural network diagrams...

AI can help you create all of these. But the key question isn't "which AI model?" (they're mostly comparable). The real question is:

**AI + what output format + what rendering tool = best result?**

This project curates **community-verified** best practices for AI-assisted scientific figure creation. Each combination includes:

- Ready-to-use prompt templates
- Real output examples with gallery
- Known limitations and workarounds
- When to use (and when not to)

## Core Idea

```
AI generates intermediate code  →  Tool renders final figure
```

AI doesn't draw directly. It generates **code** (Python / SVG / Mermaid / TikZ / PlantUML), which professional tools render into publication-quality figures. Choosing the right combination is the key.

## Gallery Preview

### AI + Python (matplotlib)

| Heatmap | Bar Chart | Violin Plot | Radar Chart |
|---------|-----------|-------------|-------------|
| ![heatmap](01-bindby-python/gallery/heatmap.png) | ![bar](01-bindby-python/gallery/bar_chart.png) | ![violin](01-bindby-python/gallery/violin_plot.png) | ![radar](01-bindby-python/gallery/radar_chart.png) |

### AI + SVG

| CNN Architecture | System Architecture |
|-----------------|-------------------|
| ![cnn](02-bindby-svg/gallery/cnn_architecture.png) | ![sys](02-bindby-svg/gallery/system_architecture.png) |

### AI + Mermaid

```mermaid
graph LR
    A([Start]) --> B[Data Collection]
    B --> C[Preprocessing]
    C --> D[Model Training]
    D --> E{Accuracy > 90%?}
    E -->|Yes| F([Deploy])
    E -->|No| C
    style A fill:#E3F2FD,stroke:#1565C0
    style F fill:#E8F5E9,stroke:#2E7D32
    style E fill:#FFF8E1,stroke:#F9A825
```

### AI + TikZ (LaTeX)

![tikz](04-bindby-tikz/gallery/neural_network.png)

> All figures above were generated using the prompt templates in this repo.

## The Five Combinations

| # | AI Output | Renderer | Best For | Difficulty | Quality |
|---|----------|----------|----------|-----------|---------|
| [01](01-bindby-python/) | **Python code** | matplotlib / seaborn / plotly | Statistical plots (bar, heatmap, boxplot...) | Medium | ⭐⭐⭐⭐⭐ |
| [02](02-bindby-svg/) | **SVG code** | Browser / Illustrator / Inkscape | Architecture diagrams, neural net diagrams, concept illustrations | Low | ⭐⭐⭐⭐ |
| [03](03-bindby-mermaid/) | **Mermaid code** | Mermaid Live / draw.io / GitHub | Flowcharts, sequence diagrams, Gantt charts | Low | ⭐⭐⭐ |
| [04](04-bindby-tikz/) | **TikZ code** | LaTeX compiler | Math figures, geometry, paper-embedded figures | High | ⭐⭐⭐⭐⭐ |
| [05](05-bindby-plantuml/) | **PlantUML code** | PlantUML renderer | UML class diagrams, system design | Medium | ⭐⭐⭐ |

## How to Choose

```
What figure do you need?
│
├─ Statistical data plots (real data to visualize)
│  └─ → 01-AI + Python ⭐ Recommended
│
├─ Flowcharts (methodology, experiment steps)
│  ├─ Quick draft → 03-AI + Mermaid
│  └─ Polished    → 03-AI + Mermaid → import into draw.io
│
├─ Architecture / Neural Network / Concept diagrams
│  ├─ Quick output  → 02-AI + SVG
│  └─ LaTeX papers  → 04-AI + TikZ
│
├─ Math / Geometry figures
│  └─ → 04-AI + TikZ
│
└─ Software system design (UML)
   └─ → 05-AI + PlantUML
```

## Quick Comparison

| | Controllability | Precision | Speed | Learning Curve | Post-editing |
|---|---|---|---|---|---|
| **Python** | High (editable code) | High (exact data) | Medium | Need Python basics | Easy in code |
| **SVG** | Low (hard to position) | Medium (visual but unstable) | Fast | Just prompting | Need Inkscape/AI |
| **Mermaid** | Medium (editable code) | Medium (limited styling) | Fastest | Minimal | Import to draw.io |
| **TikZ** | High (editable code) | Highest (publication-grade) | Slow | Need LaTeX | Edit in LaTeX |
| **PlantUML** | Medium (editable code) | Medium | Medium | Moderate | PlantUML editor |

## Academic Evidence

Every recommendation is backed by real evidence, not guesswork:

| Combination | Evidence |
|------------|---------|
| AI + Python | [MatPlotAgent (ACL 2024)](https://arxiv.org/abs/2402.11453) — 100-case benchmark by Tsinghua. GPT-4 scores 48.86 → 72.62 with iterative agent |
| AI + SVG | Massively validated in tech communities ([Zhihu](https://zhuanlan.zhihu.com/p/30636097798), [CSDN](https://blog.csdn.net/m0_37733448/article/details/146301892), [Tencent Cloud](https://cloud.tencent.com/developer/article/2517392)) |
| AI + Mermaid | [Official Mermaid AI guide (2025)](https://docs.mermaidchart.com/blog/posts/how-to-create-perfect-flowcharts-using-ai-2025-step-by-step-guide), [draw.io official support](https://www.drawio.com/blog/write-query-generate-diagram) |
| AI + TikZ | [DeTikZify (NeurIPS 2024 Spotlight)](https://arxiv.org/abs/2405.15306) — Outperforms GPT-4V, trained on 360k TikZ programs |
| AI + PlantUML | [Eraser DiagramGPT](https://www.eraser.io/diagramgpt), [doubleslash evaluation](https://blog.doubleslash.de/en/software-technologien/kuenstliche-intelligenz/revolution-in-der-diagrammerstellung-plantuml-trifft-auf-kuenstliche-intelligenz) |

## Project Structure

```
AI_PLOT/
├── README.md                     ← You are here
├── 01-bindby-python/             ← AI + Python (matplotlib/seaborn/plotly)
│   ├── README.md                 ← Detailed guide
│   ├── prompts/                  ← Prompt templates
│   ├── examples/                 ← Code examples
│   └── gallery/                  ← Output figures
├── 02-bindby-svg/                ← AI + SVG
│   └── ...
├── 03-bindby-mermaid/            ← AI + Mermaid + draw.io
│   └── ...
├── 04-bindby-tikz/               ← AI + TikZ/LaTeX
│   └── ...
└── 05-bindby-plantuml/           ← AI + PlantUML
    └── ...
```

## Contributing

Contributions welcome! You can submit:
- New prompt templates (with output screenshots)
- Lessons learned / pitfalls
- New AI + tool combinations

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

[MIT](LICENSE)
