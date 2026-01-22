import random

class SensorTemperatura:
    def ler_temperatura(self):
        if random.random() < 0.03:
            raise RuntimeError("Falha na leitura do sensor de temperatura")
        return round(random.uniform(20,80),1)