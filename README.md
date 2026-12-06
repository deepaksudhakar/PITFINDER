# PitFinder – Smart Pothole Detection and Road Maintenance Prioritization System

## Overview
PitFinder is a smart road monitoring system designed to detect potholes and help prioritize road maintenance using computer vision and risk analysis.

It combines Python, C programming, and YOLO-based object detection to identify potholes and assess their risk levels.

## Problem Statement
Potholes create road safety challenges and vehicle damage. Manual road inspection can be time-consuming and inefficient.

PitFinder aims to simplify pothole identification and help organize road maintenance priorities.

## Key Features
- AI-based pothole detection using a YOLO model.
- Image-based pothole analysis.
- C-based risk analysis.
- Risk classification based on pothole measurements.
- Python-based application interface.
- Camera and image capture support.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application interface and image processing |
| C | Risk analysis backend |
| YOLO | Pothole detection |
| OpenCV | Image processing |
| Streamlit | Web application interface |

## Project Structure

- `app.py` – Main Python application.
- `best.pt` – Trained YOLO model.
- `main.c` – C backend.
- `risk_analysis.c` – Risk calculation logic.
- `risk_analysis.h` – Header file.
- `capture_image.py` – Image capture support.
- `display_image.py` – Image display support.
- `grayscale.py` – Grayscale image processing.
- `test_camera.py` – Camera testing.

## How It Works
1. The user uploads an image or captures one using a camera.
2. The YOLO model processes the image to detect potholes.
3. Detected potholes are analyzed.
4. The C backend calculates risk levels using pothole measurements.
5. The results help identify maintenance priorities.

## Installation

Install the required Python packages:

```bash
pip install streamlit ultralytics opencv-python
```

Compile the C backend using GCC:

```bash
gcc main.c risk_analysis.c -o main.exe
```

Run the application:

```bash
streamlit run app.py
```

## Future Improvements
- GPS-based pothole location tracking.
- Live road monitoring.
- Maintenance reporting and analytics.
- Integration with municipal road maintenance systems.

## Project
**PitFinder – Smart Pothole Detection and Road Maintenance Prioritization System**
