# Ejercicio 2
#
# Programa que pida números hasta que se introduzca un cero. Debe imprimir la suma y la media de todos los números introducidos.

# Escribe tu solución debajo:

suma = 0
contador = 0

numero = int(input("Escribe un número (0 para acabar): "))

while numero != 0:
    suma += numero
    contador += 1
    numero = int(input("Escribe un número (0 para acabar): "))

if contador > 0:
    media = suma / contador
    print(f"Suma: {suma}")
    print(f"Media: {media:.2f}")
else:
    print("No has introducido ningún número")
    