import time
from monitoring_system.sensors.battery import BatterySensor
from monitoring_system.sensors.temperature import TemperatureSensor
from monitoring_system.logger.system_logger import log_info, log_error
from monitoring_system.watchdog import Watchdog
from monitoring_system.state_machine import StateMachine


battery = BatterySensor()
temp = TemperatureSensor()
watchdog = Watchdog(timeout=3)
fsm = StateMachine()


while True:
    try:
        watchdog.kick()

        voltage = battery.ler_voltage()
        temperature = temp.read_temperature()

        prev_state, new_state = fsm.update(voltage,temperature)

        if prev_state != new_state:
            log_info(f"troca de estado: {prev_state} to {new_state}")
    
        log_info(f"vbat = {voltage}V Temp= {temperature}C State={fsm.state}")
    
        time.sleep(1)

    except Exception as e:
        log_error(str(e))
        prev_state, new_state = fsm.force_safe_mode()
        log_info(f"TROCA DE ESTADO: {prev_state} -> {new_state}")
        time.sleep(2)

    


      
