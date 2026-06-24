import cv2
import tkinter as tk
from PIL import Image, ImageTk
import time
import numpy as np
from video_handler import VideoHandler
from vehicle_detector import VehicleDetector
from traffic_counter import TrafficCounter
from signal_controller import SignalController, SignalState
import config

class TrafficSignalApp:
    def __init__(self, window, window_title, video_source=0):
        self.window = window
        self.window.title(window_title)
        self.window.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        
        # Initialize components
        self.video_handler = VideoHandler(video_source)
        self.detector = VehicleDetector(config.MIN_CONTOUR_AREA)
        self.counter = TrafficCounter(config.COUNT_LINE_POSITION, config.COUNT_DIRECTION)
        self.controller = SignalController(config.GREEN_TIME, config.YELLOW_TIME, config.RED_TIME)
        
        # GUI Setup
        self.canvas = tk.Canvas(window, width=config.FRAME_WIDTH,
                               height=config.FRAME_HEIGHT)
        self.canvas.pack()
        
        self.info_frame = tk.Frame(window)
        self.info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.count_label = tk.Label(self.info_frame, text="Vehicles: 0", 
                                   font=("Arial", 16))
        self.count_label.pack(side=tk.LEFT, padx=20)
        
        self.signal_label = tk.Label(self.info_frame, text="Signal: RED", 
                                    font=("Arial", 16), fg="red")
        self.signal_label.pack(side=tk.LEFT, padx=20)
        
        self.timer_label = tk.Label(self.info_frame, text="Time: 30s", 
                                   font=("Arial", 16))
        self.timer_label.pack(side=tk.LEFT, padx=20)
        
        # Start update loop
        self.delay = config.UPDATE_INTERVAL  # milliseconds
        self.update()
        
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def update(self):
        # Get frame
        frame = self.video_handler.read_frame()
        if frame is None:
            # Create a black frame with the expected dimensions
            frame = np.zeros((config.FRAME_HEIGHT, config.FRAME_WIDTH, 3), dtype=np.uint8)
        # Ensure frame matches the display size
        if frame.shape[1] != config.FRAME_WIDTH or frame.shape[0] != config.FRAME_HEIGHT:
            frame = cv2.resize(frame, (config.FRAME_WIDTH, config.FRAME_HEIGHT))
        
        # Process frame
        detections, fg_mask = self.detector.detect(frame)
        vehicle_count = self.counter.update(detections, frame.shape[0])
        signal_state, time_in_state = self.controller.update()
        time_remaining = self.controller.get_time_remaining()
        
        # Draw detections and counting line
        line_y = int(frame.shape[0] * self.counter.line_position)
        cv2.line(frame, (0, line_y), (frame.shape[1], line_y), (0, 255, 255), 2)
        
        for det in detections:
            x, y, w, h = det['bbox']
            cx, cy = det['centroid']
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
        
        # Draw signal indicator on frame
        color = (0, 0, 255) if signal_state == SignalState.RED else \
                (0, 255, 255) if signal_state == SignalState.YELLOW else \
                (0, 255, 0)
        cv2.circle(frame, (50, 50), 20, color, -1)
        cv2.putText(frame, signal_state.name, (80, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
        
        # Update GUI labels
        self.count_label.config(text=f"Vehicles: {vehicle_count}")
        self.signal_label.config(
            text=f"Signal: {signal_state.name}",
            fg="red" if signal_state == SignalState.RED else 
                 "yellow" if signal_state == SignalState.YELLOW else "green"
        )
        self.timer_label.config(text=f"Time: {int(time_remaining)}s")
        
        # Convert frame for Tkinter
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        imgtk = ImageTk.PhotoImage(image=img)
        
        self.canvas.create_image(0, 0, anchor=tk.NW, image=imgtk)
        self.canvas.image = imgtk  # Keep reference
        
        # Schedule next update
        self.window.after(self.delay, self.update)
    
    def on_closing(self):
        self.video_handler.release()
        self.window.destroy()

# Main execution
if __name__ == "__main__":
    root = tk.Tk()
    app = TrafficSignalApp(root, "Smart Traffic Signal Control - Phase 1", config.VIDEO_SOURCE)
    root.mainloop()
