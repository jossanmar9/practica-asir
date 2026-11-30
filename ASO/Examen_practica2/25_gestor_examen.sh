#!/bin/bash

# Ejercicio 25 · 25_gestor_examen.sh — Gestor de procesos (tipo examen)
# Dificultad: ★★★★★
#
# Menú que se repite hasta elegir Salir. Cada opción en su propia función.
#   1) Procesos de un usuario: pide el usuario, comprueba que existe (id) y
#      muestra sus procesos (PID, %CPU, comando) ordenados por CPU.
#   2) Buscar por nombre: pide un nombre y muestra PID, usuario y comando de
#      los procesos con ese nombre, o "No hay procesos llamados X".
#   3) Cambiar prioridad: pide PID y valor; valida el PID con validar_pid y el
#      valor (de -20 a 19 si eres root, de 0 a 19 si no). Aplica renice.
#   4) Finalizar: pide PID, lo valida, pide confirmación (s/n). SIGTERM, espera
#      3 segundos y SIGKILL si sigue vivo.
#   5) Estadísticas: a partir del log, cuenta cuántos cambios de prioridad,
#      cuántos SIGTERM y cuántos SIGKILL hay. Si el log no existe: "Todavía
#      no hay registro".
#   6) Salir.
# Las opciones 3 y 4 registran lo que hacen en ~/gestor.log con el formato
# "fecha hora - acción - PID - comando" (acción: renice V, SIGTERM o SIGKILL).
#
# Ejemplo:
#   Opción: 5
#   Todavía no hay registro
#   Opción: 3
#   PID: 4310
#   Nuevo valor: 10
#   Prioridad de 4310 (sleep) cambiada a 10
#   Opción: 4
#   PID: 4310
#   ¿Finalizar 4310 (sleep)? (s/n): s
#   4310 finalizado con SIGTERM
#   Opción: 5
#   Cambios de prioridad: 1
#   SIGTERM: 1
#   SIGKILL: 0

# Solución:
