#!/bin/bash

# Ejercicio 01 · 01_saludo.sh — Saludo con fecha
# Dificultad: ★☆☆☆☆
#
# Recibe un nombre como parámetro y saluda mostrando también la fecha de hoy
# (formato año-mes-día).
# - Si no recibe exactamente 1 parámetro, muestra el mensaje de uso y termina
#   con código de salida 1.
#
# Ejemplo:
#   $ ./01_saludo.sh
#   Uso: ./01_saludo.sh nombre
#   $ ./01_saludo.sh Jose
#   Hola, Jose. Hoy es 2026-12-01

# Solución:
if [[ $# -ne 1 ]]; then
    echo "Uso: $0 nombre"
    exit 1
else
    echo "Hola, $1. Hoy es $(date +%F)"
fi