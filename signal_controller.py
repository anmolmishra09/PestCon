import time
from enum import Enum

class SignalState(Enum):
    RED = 1
    YELLOW = 2
    GREEN = 3

class SignalController:
    def __init__(self, green_time=30, yellow=5, red=30):
        self.green_time = green_time
        self.yellow_time = yellow
        self.red_time = red
        self.state = SignalState.RED
        self.state_start_time = time.time()
        self.time_in_state = 0
    
    def update(self):
        elapsed = time.time() - self.state_start_time
        self.time_in_state = elapsed
        
        if self.state == SignalState.GREEN and elapsed >= self.green_time:
            self.state = SignalState.YELLOW
            self.state_start_time = time.time()
        elif self.state == SignalState.YELLOW and elapsed >= self.yellow_time:
            self.state = SignalState.RED
            self.state_start_time = time.time()
        elif self.state == SignalState.RED and elapsed >= self.red_time:
            self.state = SignalState.GREEN
            self.state_start_time = time.time()
        
        return self.state, self.time_in_state
    
    def get_time_remaining(self):
        if self.state == SignalState.GREEN:
            return max(0, self.green_time - self.time_in_state)
        elif self.state == SignalState.YELLOW:
            return max(0, self.yellow_time - self.time_in_state)
        else:  # RED
            return max(0, self.red_time - self.time_in_state)
