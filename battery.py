import random

class BatterySensor:
    def ler_voltage(self):
        if random.random() < 0.1:
            raise RuntimeError("Falha na leitura do sensor de bateria")
        return round(random.uniform(2.8, 4.2), 2)