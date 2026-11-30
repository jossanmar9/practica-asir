#!/bin/bash

# Ejercicio 06 · 06_info_ruta.sh — Información de una ruta
# Dificultad: ★★☆☆☆
#
# Recibe una ruta como parámetro y dice:
# - "X no existe" si no existe.
# - "X es un directorio" si es un directorio.
# - Si es un fichero: "X es un fichero" y, debajo, si se puede leer, escribir
#   y ejecutar (sí/no).
# - Sin parámetro: mensaje de uso y código de salida 1.
#
# Ejemplo:
#   $ ./06_info_ruta.sh /etc
#   /etc es un directorio
#   $ ./06_info_ruta.sh /etc/passwd
#   /etc/passwd es un fichero
#     Lectura: sí
#     Escritura: no
#     Ejecución: no
#   $ ./06_info_ruta.sh /nada
#   /nada no existe

# Solución:
