import time 

class Watchdog:
    def __init__(self,timeout):
      self.timeout=timeout
      self.last_kick=time.time()

    def kick(self):
        self.last_kick = time.time()

    def check(self):
        if time.time() - self.last_kick > self.timeout:
          raise RuntimeError("tempo esgotado no watchdog")

