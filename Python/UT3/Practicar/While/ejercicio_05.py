# Ejercicio 5
#
# Escribir un programa que imprima todos los números pares entre dos números que se le pidan al usuario.

# Escribe tu solución debajo:

numero_1 = int(input("INtroduce el primer numero: "))
numero_2 = int(input("Introduce el segundo numero: "))

contador = numero_1

while contador <= numero_2:
    if contador % 2 == 1:
        contador +=1
        continue
    print(contador)
    contador +=1
