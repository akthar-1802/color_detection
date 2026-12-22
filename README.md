# Color Detection Project

## Project Objective
This project identifies colors in an image using Python, OpenCV and NumPy.

## Tools Used
- Python
- OpenCV
- NumPy
- Matplotlib

## Features
- Image loading
- Mouse click color detection
- RGB and HSV values
- Color filtering using sliders
- Color distribution chart
- Accuracy testing

## Dataset Source
A synthetic color test image was created for this project.
It contains red, green, blue, yellow, orange and purple areas.

## Data Preparation
- Loaded the JPG image.
- Converted OpenCV BGR values to RGB and HSV.
- Compared pixels with a predefined color palette.

## Project Files
- color_detection.py
- color_summary.py
- test_colors.py
- images/sample.jpg
- color_chart.png

## Installation
Run these commands in the terminal.

```powershell
python -m pip install opencv-python numpy matplotlib
python color_detection.py
```

## Run Chart
```powershell
python color_summary.py
```

## Run Accuracy Test
```powershell
python test_colors.py
```

## Key Insights
- RGB represents red, green and blue values.
- HSV helps filter colors using hue, saturation and brightness.
- Similar colors can be difficult to distinguish.
- The chart shows estimated color proportions in the image.

## Accuracy
Record your actual test result here after running test_colors.py.

## Chart
![Color Distribution](color_chart.png)