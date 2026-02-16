# 03 — AI + Mermaid Code (+ draw.io)

> Best for: **Flowcharts, sequence diagrams, Gantt charts, and simple architecture diagrams.**

## Gallery

### Methodology Flowchart

```mermaid
graph TD
    A([Start]) --> B[Data Collection]
    B --> C[Preprocessing]
    C --> D[Feature Engineering]
    D --> E[Train/Test Split]
    E --> F[Model Training]
    F --> G[Hyperparameter Tuning]
    G --> H[Model Evaluation]
    H --> I{Accuracy > 90%?}
    I -->|Yes| J[Select Best Model]
    J --> K[Ablation Study]
    K --> L([Deploy & Report])
    I -->|No| D
    style A fill:#E3F2FD,stroke:#1565C0,color:#1565C0
    style L fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style I fill:#FFF8E1,stroke:#F9A825,color:#F57F17
```

### Sequence Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant API as API Server
    participant PP as Preprocessor
    participant M as ML Model
    participant DB as Database
    U->>API: POST /predict (input data)
    activate API
    API->>PP: Validate & preprocess
    activate PP
    PP-->>API: Cleaned features
    deactivate PP
    API->>M: Run inference
    activate M
    M-->>API: Prediction result
    deactivate M
    API->>DB: Log prediction
    activate DB
    DB-->>API: Confirmed
    deactivate DB
    API-->>U: 200 OK (prediction + confidence)
    deactivate API
    Note over U,DB: Typical latency: 50-200ms
```

Raw `.mmd` files in [`examples/`](examples/).

## How It Works

```
You describe the flow → AI generates Mermaid code → Render in Mermaid Live / draw.io / GitHub
```

Mermaid is a text-based diagramming language. AI generates Mermaid syntax, you paste it into a renderer. The key advantage: **Mermaid code is human-readable and easy to manually edit**.

The recommended workflow for publication-quality output:

```
AI → Mermaid code → Import into draw.io → Fine-tune visually → Export PDF/PNG
```

## When to Use

- Methodology flowcharts for papers
- Experiment pipeline diagrams
- Sequence diagrams (API calls, system interactions)
- Gantt charts for project timelines
- Any diagram that is primarily **boxes and arrows**

## When NOT to Use

- Data plots with real numbers → Use [01-Python](../01-bindby-python/)
- Complex free-form diagrams (>15 nodes) → Use [02-SVG](../02-bindby-svg/) or draw.io directly
- You need advanced styling (gradients, shadows, custom shapes)

## Evidence

- [Mermaid official AI guide (2025)](https://docs.mermaidchart.com/blog/posts/how-to-create-perfect-flowcharts-using-ai-2025-step-by-step-guide) — Official best practices
- [draw.io official Mermaid support](https://www.drawio.com/blog/write-query-generate-diagram) — Direct import
- [CSDN scientific flowchart tutorial](https://blog.csdn.net/m0_74298497/article/details/146040489) — Research-focused guide
- GitHub natively renders Mermaid in markdown files

## Known Limitations

1. **Special characters break syntax** — Parentheses, quotes, and brackets in node labels cause errors. Use plain text or escape them. ([source](https://blog.csdn.net/EnjoyEDU/article/details/147135442))
2. **Limited styling** — No fine-grained control over spacing, node sizes, or exact positions. Mermaid auto-layouts everything.
3. **Not suitable for ER diagrams** — Mermaid's ER diagram support is poor compared to PlantUML. ([source](https://blog.csdn.net/Soul_Programmer_Swh/article/details/136258838))
4. **Complex diagrams get messy** — Beyond ~12 nodes, auto-layout produces confusing results.
5. **No custom shapes** — Only predefined shapes (rectangle, diamond, circle, etc.)

## Prompt Templates

### Template 1: Methodology Flowchart

```
Generate a Mermaid flowchart for the following research methodology:

Steps:
1. [Step name] - [description]
2. [Step name] - [description]
3. [Step name] - [description]
...

Decision points:
- After step [X], if [condition A] → go to step [Y], if [condition B] → go to step [Z]

Requirements:
- Use `graph TD` (top-down direction)
- Rectangles for process steps
- Diamonds for decision points
- Use clear, concise labels (max 5 words per node)
- Avoid special characters in labels (no parentheses, no quotes)
- Add style definitions for different node types
```

### Template 2: Sequence Diagram

```
Generate a Mermaid sequence diagram for the following interaction:

Actors:
- [Actor 1]
- [Actor 2]
- [Actor 3]

Flow:
1. [Actor 1] sends [message] to [Actor 2]
2. [Actor 2] processes and returns [response] to [Actor 1]
3. ...

Requirements:
- Use `sequenceDiagram`
- Include activation bars where appropriate
- Add notes for important side effects
- Use plain text labels (no special characters)
```

### Template 3: System Pipeline (for Paper)

```
Generate a Mermaid flowchart showing my research pipeline:

Pipeline:
[Input Data] → [Preprocessing] → [Feature Extraction] → [Model Training] → [Evaluation] → [Results]

For each step, add a brief sub-description below the step name.

Requirements:
- Use `graph LR` (left-right direction)
- Rounded rectangles for processing steps
- Stadium-shaped nodes for input/output
- Color coding with CSS classes:
  - Input/output: light blue
  - Processing: light green
  - Model: light orange
- Keep labels short and clean
```

## Best Practices

### 1. The Mermaid → draw.io pipeline

For publication-quality figures:
1. Get AI to generate Mermaid code
2. Paste into [Mermaid Live Editor](https://mermaid.live/) to verify
3. In draw.io: Extras → Edit Diagram → paste Mermaid code
4. draw.io converts it to editable shapes
5. Fine-tune: adjust spacing, colors, fonts, add custom styling
6. Export as PDF (vector) or high-DPI PNG

This gives you the **speed of AI + the polish of a visual editor**.

### 2. Keep node labels short

```
# Bad — too long, will break layout
A[Preprocessing step including data normalization and feature scaling]

# Good — concise
A[Preprocessing]
```

### 3. Avoid special characters

```
# Bad — parentheses break Mermaid
A[Step (optional)]

# Good — use brackets or plain text
A["Step - optional"]
```

### 4. Use subgraphs for grouping

```mermaid
graph TD
    subgraph Preprocessing
        A[Clean Data] --> B[Normalize]
    end
    subgraph Training
        C[Train Model] --> D[Validate]
    end
    B --> C
```

## Rendering Tools

| Tool | How | Best For |
|------|-----|---------|
| **[Mermaid Live Editor](https://mermaid.live/)** | Paste code, instant preview | Quick verification |
| **[draw.io](https://app.diagrams.net/)** | Extras → Edit Diagram → paste | Publication-quality editing |
| **GitHub** | Put in markdown code block with `mermaid` tag | README diagrams |
| **VS Code** | Install "Mermaid Preview" extension | Editing in IDE |
| **Notion** | Native Mermaid support in code blocks | Documentation |

## Mermaid vs draw.io — Not Either/Or

Common misconception: you have to choose between Mermaid and draw.io.

The truth: **they work together**.

- Mermaid = fast drafting (AI generates code in seconds)
- draw.io = precise finishing (visual editing for publication)
- Workflow: AI → Mermaid → draw.io → Export

## Related Resources

- [Mermaid Live Editor](https://mermaid.live/) — Official online editor
- [draw.io](https://app.diagrams.net/) — Free diagramming tool
- [Mermaid Documentation](https://mermaid.js.org/) — Full syntax reference
- [Mermaid to LaTeX/TikZ Converter](https://www.underleaf.ai/tools/mermaid-to-latex) — Convert for LaTeX papers
