# Neural Network Architecture Diagram

## Prompt

```
Create an SVG diagram of a CNN image classification architecture.

Structure (left to right):
1. Input: 224x224x3 RGB image
2. Conv Block 1: Conv2D(64) + ReLU + MaxPool → 112x112x64
3. Conv Block 2: Conv2D(128) + ReLU + MaxPool → 56x56x128
4. Conv Block 3: Conv2D(256) + ReLU + MaxPool → 28x28x256
5. Flatten → 200704
6. FC Layer: 512 + ReLU + Dropout(0.5)
7. Output: Softmax → 10 classes

Style requirements:
- Horizontal layout, left to right
- Each layer as a rounded rectangle, height proportional to feature map size
- Color scheme:
  - Input: #E3F2FD (light blue)
  - Conv layers: #FFF3E0 (light orange)
  - Pooling: #E8F5E9 (light green)
  - FC layers: #F3E5F5 (light purple)
  - Output: #FFEBEE (light red)
- Arrows between layers showing data flow
- Label on each block: layer name (top), dimensions (bottom)
- Canvas size: 1200x400
- Font: Arial, 11px for names, 9px for dimensions
- No overlapping elements, minimum 15px gap between all elements
- White background
- 2px border on each block, slightly darker than fill color
```

## Expected Output

A horizontal CNN architecture diagram with color-coded layers, dimension labels, and flow arrows.

## Notes

- Adjust layer count and dimensions for your specific model
- For very deep networks (>10 layers), group similar layers or use "..." notation
- Open the SVG in Inkscape for fine-tuning before publication
