# Video Settings
VIDEO_SOURCE = 0  # 0 for webcam, or path to video file (e.g., "assets/sample_traffic.mp4")
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Detection Settings
MIN_CONTOUR_AREA = 500
BACKGROUND_HISTORY = 500
BACKGROUND_VAR_THRESHOLD = 50

# Counting Line
COUNT_LINE_POSITION = 0.6  # 60% of frame height
COUNT_DIRECTION = 'up'     # Count vehicles moving upward

# Signal Timing (seconds)
GREEN_TIME = 30
YELLOW_TIME = 5
RED_TIME = 30

# GUI Settings
UPDATE_INTERVAL = 15  # milliseconds (~60 FPS)
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
