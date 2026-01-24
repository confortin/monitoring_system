import time
from monitoring_system.logger.system_logger import log_info

class SystemController:
    def __init__(self, battery, temperature):
        self.battery = battery
        self.temperature = temperature

    def handle_state(self, state):
        if state == "NORMAL":
            return self._normal_mode()
        elif state == "LOW_POWER":
            return self._low_power_mode()
        elif state == "ERROR":
            return self._error_mode()
        elif state == "SAFE_MODE":
            return self._safe_mode()
        elif state == "INIT":
            return 3.7, 25.0  # valor inicial fake
        else:
            return None, None

    def _normal_mode(self):
        voltage = self.battery.ler_voltage()
        temperature = self.temperature.read_temperature()
        log_info(f"[NORMAL] Voltage={voltage}V, Temp={temperature}C")
        time.sleep(1)
        return voltage, temperature

    def _low_power_mode(self):
        voltage = self.battery.ler_voltage()
        log_info(f"[LOW_POWER] Vbat={voltage}V (temp disabled)")
        time.sleep(3)
        return voltage, None

    def _error_mode(self):
        log_info("[ERROR] Tentando recuperação...")
        time.sleep(2)
        return None, None

    def _safe_mode(self):
        log_info("[SAFE_MODE] Sistema em modo seguro")
        time.sleep(5)
        return None, None
