import time
from monitoring_system.sensors.battery import BatterySensor
from monitoring_system.sensors.temperature import TemperatureSensor
from monitoring_system.logger.system_logger import log_info, log_error
from monitoring_system.watchdog import Watchdog
from monitoring_system.state_machine import StateMachine
from monitoring_system.controller import SystemController


battery = BatterySensor()
temp = TemperatureSensor()
watchdog = Watchdog(timeout=3)
fsm = StateMachine()
controller = SystemController(battery, temp)


while True:
    try:
        watchdog.kick()

        voltage, temperature = controller.handle_state(fsm.state)

        if voltage is not None and temperature is not None:
             prev_state, new_state = fsm.update(voltage, temperature)
             if prev_state != new_state:
                 log_info(f"TROCA DE ESTADO: {prev_state} -> {new_state}")
    
      
        time.sleep(0.1)

    except Exception as e:
        log_error(str(e))
        prev_state, new_state = fsm.force_safe_mode()
        log_info(f"TROCA DE ESTADO: {prev_state} -> {new_state}")
        time.sleep(2)

    


      
