# monitoring_system

execute o programa com o seguinte codigo no terminal:

python -m monitoring_system.main

Este projeto é uma simulação de um sistema embarcado em Python que monitora bateria e temperatura, trata falhas de sensores e ajusta seu comportamento conforme o estado do sistema.

Ele utiliza uma máquina de estados (FSM), watchdog simulado e logging estruturado para reproduzir cenários reais de firmware.

O sistema é tolerante a falhas, possui modo seguro (SAFE_MODE) e modos de economia de energia (LOW_POWER).
Toda a arquitetura é modular, com separação clara entre sensores, controle de estado e ações por estado.
O objetivo é fortalecer a base prática em sistemas embarcados sem a necessidade de hardware físico.
