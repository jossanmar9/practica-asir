# Ejercicio 1
#
# Crea un programa que pida un número y calcule su factorial (El factorial de un número es el producto de todos los enteros entre 1 y el propio número y se representa por el número seguido de un signo de exclamación. Por ejemplo 5! = 1x2x3x4x5=120).

# Escribe tu solución debajo:

numero = int(input("Introduce un número: "))

factorial = 1          # 1. valor inicial: per a multiplicar es comença en 1
comptador = 1

while comptador <= numero:
    factorial = factorial * comptador   # 2. el nou = l'anterior × comptador
    comptador += 1

print(f"{numero}! = {factorial}")       # 3. mostrar el resultat
    