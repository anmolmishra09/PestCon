# Smart Traffic Signal Control System - Phase 1

## Overview
This project implements a real-time traffic signal control system using computer vision techniques. Phase 1 focuses on:

- Real-time video processing with OpenCV
- Basic vehicle detection using background subtraction
- Vehicle counting using line-crossing detection
- Fixed-time traffic light control simulation
- Tkinter-based GUI for visualization

## Features
- Real-time video input (webcam or video file)
- Background subtraction for moving object detection
- Contour analysis for vehicle-like object filtering
- Centroid-based tracking for accurate vehicle counting
- Fixed-time traffic light state machine (Red-Yellow-Green)
- Real-time GUI showing video feed, vehicle count, and signal status

## Requirements
- Python 3.8+
- OpenCV
- Pillow (PIL)
- NumPy
- SciPy (optional, for enhanced tracking)

## Installation
```bash
# Clone or create the project directory
mkdir traffic-signal-system && cd traffic-signal-system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Optional: Install SciPy for enhanced tracking
pip install scipy
```

## Usage
1. Place a sample traffic video in the `assets/` folder (optional)
   - You can download sample traffic videos from sites like Pexels or Pixabay
   - Name it `sample_traffic.mp4` or update `VIDEO_SOURCE` in `config.py`

2. Run the application:
```bash
python main.py
```

3. The application will:
   - Open a window showing the video feed
   - Display a yellow counting line (adjustable in config.py)
   - Show real-time vehicle count
   - Display current traffic signal state and time remaining
   - Draw bounding boxes and centroids around detected vehicles

## Configuration
Edit `config.py` to adjust:
- Video source (webcam index or video file path)
- Detection sensitivity (minimum contour area)
- Counting line position and direction
- Traffic signal timing
- GUI window size

## Resume-Worthy Skills Demonstrated
- Computer Vision: Background subtraction, contour detection, object tracking
- Real-time Systems: Frame-rate conscious processing, state machines
- Software Engineering: Modular architecture, OOP design, separation of concerns
- GUI Development: Tkinter-based real-time visualization
- Data Processing: Centroid tracking, line-crossing detection logic

## Next Steps (Phase 2 Enhancements)
1. Replace background subtraction with YOLOv8/TinyYOLO for better vehicle detection
2. Implement adaptive signal timing based on traffic density
3. Add multiple approaches (North-South, East-West) with coordinated signals
4. Develop web-based dashboard using Flask/Dash
5. Add data logging to CSV/SQLite for traffic analysis
6. Implement configuration GUI for real-time parameter tuning
7. Consider Raspberry Pi GPIO integration for physical traffic light control

## Troubleshooting
- **No video feed**: Check your webcam index or video file path in `config.py`
- **Poor detection**: Adjust `MIN_CONTOUR_AREA` in `config.py` based on your video resolution
- **Missing SciPy**: Install with `pip install scipy` for enhanced tracking, or the basic tracker will still work
- **Performance issues**: Reduce `FRAME_WIDTH` and `FRAME_HEIGHT` in `config.py`
