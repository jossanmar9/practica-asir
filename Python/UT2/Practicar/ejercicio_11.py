# Ejercicio 11: Manipulación básica de cadenas
#
# Pide al usuario que ingrese su nombre completo. Después, realiza las siguientes acciones:
#
#     Imprime el nombre en mayúsculas.
#     Imprime el nombre en minúsculas.
#     Imprime solo la primera letra de cada palabra en mayúscula.
#     Muestra cuántos caracteres tiene el nombre, excluyendo los espacios.

# Escribe tu solución debajo:

nom = input("Escriu el teu noum complet: ")

majuscula = nom.upper()
minuscula = nom.lower()
titol = nom.title()
carcters = len(nom.replace(" ", ""))

print(majuscula)
print(minuscula)
print(titol)
print(carcters)