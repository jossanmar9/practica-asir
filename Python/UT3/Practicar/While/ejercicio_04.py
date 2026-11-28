# Ejercicio 4
#
# Programa que pida caracteres e imprima VOCAL si son vocales y NO VOCAL en caso contrario, el programa termina cuando se introduce un espacio. Cuando pidas el carácter, asegúrate de que el usuario solo introduce un carácter (y no varios) con un bucle.

# Escribe tu solución debajo:

letra = ""

while letra != " ":
    letra = input("Esribe una letra (introduce esacio para salir): ")
    while len(letra) != 1:
        print("Has escrito mas de un carácter")
        letra = input("Exribe una letra (introduce esacio para salir): ")
    if letra != " ":
        if letra in "aeiouAEIOU":
            print("VOCAL")
        elif letra in "qwrtypsdfghjklñzxcvbnmQWRTYPSDFGHJKLÑZXCVBNM":
            print("NO VOCAL")
        else:
            print("NO CONTEMPLADO")