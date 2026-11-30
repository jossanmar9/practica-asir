#!/bin/bash

# Ejercicio 19 · 19_config_puerto.sh — Configuración y puerto
# Dificultad: ★★★★☆
#
# Recibe un fichero de configuración (como app.conf) y, opcionalmente, un
# número de puerto.
# - Siempre: muestra el fichero sin comentarios (líneas que empiezan por #)
#   ni líneas vacías.
# - Si recibe el puerto: comprueba que es un número entre 1 y 65535 y crea
#   una copia llamada FICHERO.nuevo con la línea "Port ..." cambiada por el
#   nuevo puerto. El original no se modifica.
#
# Ejemplo:
#   $ ./19_config_puerto.sh app.conf
#   Port 8080
#   Host localhost
#   User www-data
#   LogLevel info
#   $ ./19_config_puerto.sh app.conf 9090
#   Port 8080
#   Host localhost
#   User www-data
#   LogLevel info
#   Creado app.conf.nuevo con Port 9090
#   $ ./19_config_puerto.sh app.conf 70000
#   ...
#   Error: el puerto debe estar entre 1 y 65535

# Solución:
