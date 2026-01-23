class StateMachine:
    
    def __init__(self):
        self.state = "INIT"
    
    def update(self, voltage, temperature):
        prev_state = self.state

        if voltage < 3.3:
            self.state = "LOW_POWER"
        elif temperature > 70:
            self.state = "ERROR"
        else:
            self.state = "NORMAL"
        
        return prev_state, self.state
    
    def force_safe_mode(self):
        prev_state = self.state
        self.state = "SAFE_MODE"
        return prev_state, self.state
    