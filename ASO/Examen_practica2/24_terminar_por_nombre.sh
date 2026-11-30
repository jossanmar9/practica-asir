#!/bin/bash

# Ejercicio 24 · 24_terminar_por_nombre.sh — Terminar procesos por nombre
# Dificultad: ★★★★☆
#
# Recibe el nombre de un proceso.
# - Si no hay ninguno con ese nombre: "No hay procesos llamados X" y código 1.
# - Si hay: muestra cuántos son y sus PID, y pregunta "¿Terminarlos? (s/n): ".
# - Si se responde s: a cada uno le envía SIGTERM; espera 3 segundos y, a los
#   que sigan vivos, SIGKILL. Cada proceso terminado se registra en
#   ~/terminados.log con el formato "fecha hora - SEÑAL - PID - comando".
# - Si se responde otra cosa: "Cancelado".
#
# Ejemplo:
#   $ sleep 1000 & sleep 1000 &
#   $ ./24_terminar_por_nombre.sh sleep
#   Procesos sleep: 2 (4310 4311)
#   ¿Terminarlos? (s/n): s
#   4310 terminado con SIGTERM
#   4311 terminado con SIGTERM
#   $ cat ~/terminados.log
#   2026-12-01 10:25:22 - SIGTERM - 4310 - sleep
#   2026-12-01 10:25:22 - SIGTERM - 4311 - sleep

# Solución:
