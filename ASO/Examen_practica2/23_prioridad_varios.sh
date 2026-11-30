#!/bin/bash

# Ejercicio 23 · 23_prioridad_varios.sh — Prioridad a varios procesos
# Dificultad: ★★★★☆
#
# Recibe un valor nice y uno o más PID: ./23_prioridad_varios.sh valor pid...
# - Necesita al menos 2 parámetros; si no, mensaje de uso y código 1.
# - El valor debe ser un número entre -20 y 19; si no eres root, solo entre
#   0 y 19. Si no lo cumple: "Error: el valor debe estar entre MIN y 19".
# - Para cada PID: si no es válido, "PID X: no válido"; si lo es, le aplica
#   la prioridad con renice y muestra "PID X (COMANDO): prioridad V".
# - Al final: "Cambiados: N".
#
# Ejemplo:
#   $ ./23_prioridad_varios.sh 10 4310 4311 999999
#   PID 4310 (sleep): prioridad 10
#   PID 4311 (sleep): prioridad 10
#   PID 999999: no válido
#   Cambiados: 2
#   $ ./23_prioridad_varios.sh -5 4310
#   Error: el valor debe estar entre 0 y 19

# Solución:
