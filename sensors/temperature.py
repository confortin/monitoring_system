
import random

class TemperatureSensor:
    def read_temperature(self):
        if random.random() < 0.03:
            raise RuntimeError("Falha no sensor de temperatura")

        return round(random.uniform(20, 80), 1)