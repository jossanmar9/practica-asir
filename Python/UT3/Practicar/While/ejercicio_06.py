# Ejercicio 6
#
# Realizar un programa que muestre la tabla de multiplicar de un número introducido por teclado.

# Escribe tu solución debajo:

numero = int(input("Inroduce un numero: "))

contador = 1

while contador <= 10:
    multiplica = numero * contador
    print(f"{numero} x {contador} = {multiplica}")
    contador += 1