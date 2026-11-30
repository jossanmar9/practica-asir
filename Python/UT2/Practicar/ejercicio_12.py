# Ejercicio 12: Uso de f-strings
#
# Pide al usuario que escriba el nombre de su asignatura favorita, su número de créditos y su calificación. Muestra un mensaje como este usando un f-string:
#
# Mi asignatura favorita es [asignatura], tiene [créditos] créditos y obtuve una calificación de [calificación].

# Escribe tu solución debajo:

asignatura = input("Escriu la teua asignatura favorita: ")
credits = int(input("Escriu el numero de crèdits: "))
nota = float(input("Escriu la nota: "))

print(f"La meua assignatura favorita es {asignatura}, te {credits} crèdits i tinguí una nota de {nota} punts.")

