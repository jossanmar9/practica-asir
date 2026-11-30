#!/bin/bash

# Ejercicio 15 · 15_validar_correos.sh — Validar correos
# Dificultad: ★★★☆☆
#
# Lee el fichero que recibe como parámetro (un correo por línea, por
# ejemplo correos.txt) y dice si cada correo es válido o no.
# Un correo es válido si tiene: letras, números, puntos o _ antes de la @,
# una sola @, y después un dominio con al menos un punto (por ejemplo
# gmail.com o alu.edu.gva.es).
# Al final muestra cuántos son válidos.
#
# Ejemplo:
#   $ ./15_validar_correos.sh correos.txt
#   ana@gmail.com: válido
#   pep.lopez@alu.edu.gva.es: válido
#   mal_correo.com: NO válido
#   luis@@hotmail.com: NO válido
#   maria_22@yahoo.es: válido
#   @sinusuario.com: NO válido
#   Válidos: 3 de 6

# Solución:
