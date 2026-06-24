import numpy as np
from collections import defaultdict

# Try to import scipy for better tracking, fall back to simple method if not available
try:
    from scipy.spatial import distance as dist
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False

class TrafficCounter:
    def __init__(self, line_position=0.5, direction='up'):
        """
        line_position: 0.0 to 1.0 (fraction of frame height)
        direction: 'up' or 'down' for counting direction
        """
        self.line_position = line_position
        self.direction = direction
        self.count = 0
        self.tracked_objects = {}  # id -> {'centroid': (x,y), 'counted': bool, 'prev_centroid': (x,y)}
        self.next_id = 0
        self.max_disappeared = 10  # How many frames to keep an object before removing
        self.disappeared = defaultdict(int)  # id -> frames not seen
    
    def update(self, detections, frame_height):
        line_y = int(frame_height * self.line_position)
        
        # If no detections, increment disappeared counter
        if len(detections) == 0:
            for obj_id in list(self.disappeared.keys()):
                self.disappeared[obj_id] += 1
                if self.disappeared[obj_id] > self.max_disappeared:
                    self._deregister(obj_id)
            return self.count
        
        # Convert detections to centroids
        input_centroids = np.array([d['centroid'] for d in detections])
        
        # If no objects currently tracked, register all detections
        if len(self.tracked_objects) == 0:
            for i in range(len(input_centroids)):
                self._register(input_centroids[i])
        else:
            # Match existing objects to detections
            object_centroids = np.array([obj['centroid'] for obj in self.tracked_objects.values()])
            object_ids = list(self.tracked_objects.keys())
            
            if SCIPY_AVAILABLE and len(object_centroids) > 0 and len(input_centroids) > 0:
                # Compute distance between each pair of object and input centroids
                D = dist.cdist(object_centroids, input_centroids)
                
                # Find the smallest value in the distance matrix and then set the
                # row and column to large numbers so they aren't considered again
                rows = D.min(axis=1).argsort()
                cols = D.argmin(axis=1)[rows]
                
                # Keep track of which rows and columns we've already examined
                used_rows = set()
                used_cols = set()
                
                # Loop over the combination of the (row, column) index tuples
                for (row, col) in zip(rows, cols):
                    # If we have already examined the row or column, skip it
                    if row in used_rows or col in used_cols:
                        continue
                    
                    # If the distance between centroids is greater than some max distance,
                    # do not associate the two centroids to the same object
                    if D[row, col] > 50:  # Maximum distance threshold
                        continue
                    
                    # Otherwise, grab the object ID for the current row,
                    # set its new centroid, and reset the disappeared counter
                    object_id = object_ids[row]
                    self.tracked_objects[object_id]['centroid'] = input_centroids[col]
                    
                    # Check for line crossing
                    old_y = self.tracked_objects[object_id].get('prev_centroid', input_centroids[col])[1]
                    new_y = input_centroids[col][1]
                    
                    if not self.tracked_objects[object_id]['counted']:
                        if self.direction == 'up' and old_y > line_y and new_y <= line_y:
                            self.count += 1
                            self.tracked_objects[object_id]['counted'] = True
                        elif self.direction == 'down' and old_y < line_y and new_y >= line_y:
                            self.count += 1
                            self.tracked_objects[object_id]['counted'] = True
                    
                    # Store previous centroid for next frame comparison
                    self.tracked_objects[object_id]['prev_centroid'] = self.tracked_objects[object_id]['centroid']
                    
                    used_rows.add(row)
                    used_cols.add(col)
                
                # Handle unmatched detections (new objects)
                unused_rows = set(range(0, D.shape[0])).difference(used_rows)
                unused_cols = set(range(0, D.shape[1])).difference(used_cols)
                
                # Register new objects for unused columns
                for col in unused_cols:
                    self._register(input_centroids[col])
                
                # Deregister objects for unused rows
                for row in unused_rows:
                    object_id = object_ids[row]
                    self.disappeared[object_id] += 1
                    
                    if self.disappeared[object_id] > self.max_disappeared:
                        self._deregister(object_id)
            else:
                # Fallback simple tracking if scipy not available or no objects
                # For simplicity, we'll just register all detections as new objects
                # and not do tracking (less accurate but functional)
                for centroid in input_centroids:
                    self._register(centroid)
        
        return self.count
    
    def _register(self, centroid):
        self.tracked_objects[self.next_id] = {
            'centroid': centroid,
            'counted': False,
            'prev_centroid': centroid
        }
        self.disappeared[self.next_id] = 0
        self.next_id += 1
    
    def _deregister(self, object_id):
        del self.tracked_objects[object_id]
        del self.disappeared[object_id]
