#!/bin/bash

# Ejercicio 21 · 21_procesos_usuario.sh — Resumen de procesos de un usuario
# Dificultad: ★★★☆☆
#
# Recibe un nombre de usuario como parámetro.
# - Si no existe en el sistema (id): "Error: el usuario X no existe" y código 1.
# - Si existe: muestra cuántos procesos tiene y sus 3 procesos que más CPU
#   consumen (PID, %CPU y comando), ordenados de mayor a menor.
#
# Ejemplo:
#   $ ./21_procesos_usuario.sh jose
#   jose tiene 12 procesos
#   Los 3 que más CPU consumen:
#       PID %CPU COMMAND
#      2154  2.1 firefox
#      1980  0.5 gnome-shell
#      4310  0.0 sleep
#   $ ./21_procesos_usuario.sh pepito
#   Error: el usuario pepito no existe

# Solución:
