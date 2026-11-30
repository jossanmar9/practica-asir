#!/bin/bash

# Ejercicio 20 · 20_agenda.sh — Agenda de teléfonos (menú)
# Dificultad: ★★★★☆
#
# Menú que se repite hasta elegir Salir. Guarda los contactos en
# agenda.txt con el formato nombre;telefono. Cada opción en su función:
#   1) Añadir contacto: pide nombre y teléfono. El teléfono debe tener
#      exactamente 9 cifras; si no, "Error: teléfono no válido".
#      Si el nombre ya existe: "Error: X ya está en la agenda".
#   2) Buscar: pide un nombre y muestra su teléfono o "X no está en la agenda".
#   3) Listar: muestra todos los contactos ("nombre: teléfono") y cuántos hay.
#      Si la agenda no existe o está vacía: "La agenda está vacía".
#   4) Salir.
#
# Ejemplo:
#   1) Añadir  2) Buscar  3) Listar  4) Salir
#   Opción: 1
#   Nombre: ana
#   Teléfono: 612345678
#   Contacto añadido
#   Opción: 2
#   Nombre: ana
#   ana: 612345678
#   Opción: 3
#   ana: 612345678
#   Total: 1

# Solución:
