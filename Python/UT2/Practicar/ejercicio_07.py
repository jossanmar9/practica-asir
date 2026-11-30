# Ejercicio 7: Subcadenas (Slicing)
#
# Pide al usuario que escriba una frase. Luego, muestra:
#
#     Los primeros 5 caracteres.
#     Los últimos 5 caracteres.
#     Todos los caracteres en posiciones pares.

# Escribe tu solución debajo:

frase = input("Escriu una frase: ")

primers = frase[0:6]
ultims = frase[-5:]
parells = frase[1::2]

print(primers)
print(ultims)
print(parells)