# Methodology Flowchart

## Prompt

```
Generate a Mermaid flowchart for a machine learning research methodology:

Steps:
1. Data Collection - gather raw dataset
2. Data Preprocessing - cleaning, normalization, augmentation
3. Feature Engineering - extract and select features
4. Train/Test Split - 80/20 stratified split
5. Model Training - train multiple candidate models
6. Hyperparameter Tuning - grid search with cross-validation
7. Model Evaluation - compare on test set
8. Decision: Best model accuracy > 90%?
   - Yes: Deploy Model
   - No: Go back to Feature Engineering

Use graph TD direction.
Use rectangles for process steps.
Use diamonds for decisions.
Use stadium shapes for start/end.
Keep labels concise (max 4 words per node).
Avoid special characters in labels.
```

## Expected Mermaid Output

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
    I -->|Yes| J([Deploy Model])
    I -->|No| D

    style A fill:#E3F2FD,stroke:#1565C0
    style J fill:#E8F5E9,stroke:#2E7D32
    style I fill:#FFF8E1,stroke:#F9A825
```

## Post-Processing

1. Paste into [Mermaid Live Editor](https://mermaid.live/) to verify
2. Import into draw.io for fine-tuning (Extras > Edit Diagram)
3. Adjust spacing and colors in draw.io
4. Export as PDF or high-DPI PNG

## Notes

- This template works for most ML paper methodology sections
- Replace step names with your actual methodology
- For more complex flows, use subgraphs to group related steps
