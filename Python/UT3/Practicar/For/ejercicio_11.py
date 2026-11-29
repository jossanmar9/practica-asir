# Ejercicio 11
#
# Escribe un programa que diga si un número introducido por teclado es o no primo. Un número primo es aquel que sólo es divisible entre él mismo y la unidad. Utiliza la estructura for-else.
#
# Nota: Es suficiente probar hasta la raíz cuadrada del número para ver si es divisible por algún otro número.

# Escribe tu solución debajo:

numero = int(input("Introduce un numero: "))

for d in range(2, numero):
        if numero % d == 0:
            print("No es primo)")
            break
else:
    print("Es primo")

