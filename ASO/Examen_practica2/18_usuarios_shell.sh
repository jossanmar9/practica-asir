#!/bin/bash

# Ejercicio 18 · 18_usuarios_shell.sh — Usuarios con una shell
# Dificultad: ★★★☆☆
#
# Recibe un fichero con el formato de /etc/passwd (prueba con passwd.txt) y
# una shell (por ejemplo /bin/bash). Muestra el nombre y el directorio
# personal de los usuarios que usan esa shell, y cuántos son.
# - Si no recibe 2 parámetros o el fichero no existe: error y código 1.
#
# Ejemplo:
#   $ ./18_usuarios_shell.sh passwd.txt /bin/bash
#   root -> /root
#   jose -> /home/jose
#   ana -> /home/ana
#   Total: 3
#   $ ./18_usuarios_shell.sh passwd.txt /bin/zsh
#   Total: 0

# Solución:
