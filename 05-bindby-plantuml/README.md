# 05 — AI + PlantUML Code

> Best for: **UML diagrams — class diagrams, sequence diagrams, component diagrams, use case diagrams.** Primarily useful for software engineering papers.

## How It Works

```
You describe the system → AI generates PlantUML code → Render with PlantUML server/tool
```

PlantUML is a text-based UML diagramming language. AI generates the code, and you render it through the PlantUML server or local tools.

## When to Use

- Software architecture papers (class diagrams, component diagrams)
- API interaction documentation (sequence diagrams)
- System design figures with UML notation
- You need **more customization than Mermaid** for UML-specific diagrams

## When NOT to Use

- Simple flowcharts → Use [03-Mermaid](../03-bindby-mermaid/) (simpler, better ecosystem)
- Non-UML diagrams → Use [02-SVG](../02-bindby-svg/) or [03-Mermaid](../03-bindby-mermaid/)
- Data plots → Use [01-Python](../01-bindby-python/)
- Your paper has nothing to do with software systems

## Evidence

- [Eraser DiagramGPT](https://www.eraser.io/diagramgpt) — AI diagram generator with PlantUML support
- [doubleslash evaluation](https://blog.doubleslash.de/en/software-technologien/kuenstliche-intelligenz/revolution-in-der-diagrammerstellung-plantuml-trifft-auf-kuenstliche-intelligenz) — Industry assessment of AI + PlantUML

Key finding: AI lowers the barrier for PlantUML beginners, but **domain expertise is still needed** to verify diagram correctness. AI cannot fill in missing domain knowledge.

## Known Limitations

1. **Niche use case** — Most scientific papers don't need UML. This is mainly for CS/software engineering.
2. **AI lacks domain knowledge** — It can generate syntactically correct PlantUML, but may misrepresent system relationships. ([source](https://blog.doubleslash.de/en/software-technologien/kuenstliche-intelligenz/revolution-in-der-diagrammerstellung-plantuml-trifft-auf-kuenstliche-intelligenz))
3. **Mermaid covers most cases** — For simple sequence diagrams and flowcharts, Mermaid is sufficient and has better ecosystem support.
4. **Less visual control** — Auto-layout means you can't precisely position elements.

## Prompt Templates

### Template 1: Class Diagram

```
Generate PlantUML code for a class diagram of the following system:

Classes:
- [ClassName1]: attributes [list], methods [list]
- [ClassName2]: attributes [list], methods [list]
...

Relationships:
- [Class1] inherits from [Class2]
- [Class1] has a composition relationship with [Class3]
- [Class2] has an association with [Class4]

Requirements:
- Use proper UML notation (<<interface>>, <<abstract>>, etc.)
- Group related classes with packages
- Include visibility modifiers (+, -, #)
- Clean layout
```

### Template 2: Sequence Diagram

```
Generate PlantUML code for a sequence diagram:

Participants:
- [Actor/System 1]
- [Actor/System 2]
- [Actor/System 3]

Flow:
1. [Participant1] -> [Participant2]: [message]
2. [Participant2] -> [Participant3]: [message]
3. [Participant3] --> [Participant2]: [response]
...

Requirements:
- Include activation bars
- Add alt/opt/loop fragments where applicable
- Use notes for important side effects
- Color-code different participants
```

### Template 3: Component Diagram

```
Generate PlantUML code for a system component diagram:

Components:
- [Component 1] — [description]
- [Component 2] — [description]
...

Interfaces:
- [Component 1] provides [Interface A]
- [Component 2] requires [Interface A]

Dependencies:
- [describe dependencies]

Requirements:
- Use proper UML component notation
- Group components into packages/layers
- Show interfaces with lollipop/socket notation
- Include brief stereotypes
```

## Best Practices

### 1. Verify system relationships

AI-generated UML often has incorrect cardinality or relationship types. Always verify:
- Is it aggregation or composition?
- Is the dependency direction correct?
- Are interface contracts accurate?

### 2. Use PlantUML themes for publication

```plantuml
!theme cerulean
```

PlantUML ships with built-in themes. Use one for consistent, professional styling.

### 3. Consider Mermaid first

Before using PlantUML, ask yourself: can Mermaid handle this? If yes, use Mermaid — it has better tooling (GitHub rendering, draw.io import, wider editor support).

Use PlantUML only when you need:
- Advanced UML features (stereotypes, packages, complex relationships)
- Better customization options
- Specific diagram types Mermaid doesn't support well

## Rendering Tools

| Tool | How |
|------|-----|
| **[PlantUML Online Server](https://www.plantuml.com/plantuml/)** | Paste code, get image |
| **[Eraser](https://www.eraser.io/ai/plantuml-editor)** | AI-powered PlantUML editor |
| **VS Code** | Install "PlantUML" extension |
| **IntelliJ IDEA** | Built-in PlantUML support |

## Related Resources

- [PlantUML Official](https://plantuml.com/) — Documentation and online renderer
- [Eraser DiagramGPT](https://www.eraser.io/diagramgpt) — AI diagram generator
- [PlantUML Themes](https://plantuml.com/theme) — Built-in styling themes
