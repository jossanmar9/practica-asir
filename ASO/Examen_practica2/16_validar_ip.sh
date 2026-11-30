#!/bin/bash

# Ejercicio 16 · 16_validar_ip.sh — Validar una IP
# Dificultad: ★★★★☆
#
# Recibe una dirección IP y comprueba:
# 1. Que tiene el formato de 4 números de 1 a 3 cifras separados por puntos.
# 2. Que cada número está entre 0 y 255.
# Muestra "X es una IP válida" o el motivo por el que no lo es.
#
# Ejemplo:
#   $ ./16_validar_ip.sh 192.168.1.10
#   192.168.1.10 es una IP válida
#   $ ./16_validar_ip.sh 192.168.1
#   Error: 192.168.1 no tiene formato de IP
#   $ ./16_validar_ip.sh 192.168.300.1
#   Error: 300 es mayor que 255

# Solución:
