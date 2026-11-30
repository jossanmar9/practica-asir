#!/bin/bash

# Ejercicio 17 · 17_informe_log.sh — Informe de un log
# Dificultad: ★★★☆☆
#
# Recibe un fichero de log (como servidor.log) y muestra:
# - Cuántas líneas tiene.
# - Cuántas son INFO, WARNING y ERROR.
# - Las líneas de ERROR, mostrando solo la hora y el mensaje.
# - Sin parámetro o si el fichero no existe: mensaje de error y código 1.
#
# Ejemplo:
#   $ ./17_informe_log.sh servidor.log
#   Líneas: 8
#   INFO: 4
#   WARNING: 2
#   ERROR: 2
#   Errores:
#   08:10:45 No se puede conectar a la base de datos
#   08:11:30 Tiempo de espera agotado

# Solución:
