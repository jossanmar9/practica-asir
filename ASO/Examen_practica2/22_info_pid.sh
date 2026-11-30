#!/bin/bash

# Ejercicio 22 · 22_info_pid.sh — Información de un PID
# Dificultad: ★★★☆☆
#
# Crea la función validar_pid (devuelve 0 si el parámetro es un número y el
# proceso existe, 1 si no). El script recibe un PID y, si es válido, muestra
# su comando, su usuario y su prioridad (nice), cada dato en una línea.
# Si no es válido: "Error: el PID X no es válido o no existe".
#
# Ejemplo:
#   $ sleep 1000 &
#   [1] 4310
#   $ ./22_info_pid.sh 4310
#   PID: 4310
#   Comando: sleep
#   Usuario: jose
#   Prioridad: 0
#   $ ./22_info_pid.sh abc
#   Error: el PID abc no es válido o no existe

# Solución:
