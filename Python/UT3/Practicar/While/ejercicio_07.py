# Ejercicio 7
#
# Escribe un programa que, dados dos números, uno real (base) y un entero positivo (exponente), saque por pantalla el resultado de la potencia. No se puede utilizar el operador de potencia. Para pedir el exponente, utiliza un bucle en el que obligues al usuario a introducir un número positivo.

# Escribe tu solución debajo:

base = float(input("Base: "))
exponente = int(input("Exponente: "))

while exponente < 1:
    print("El exponente tiene que ser un número positivo:")
    exponente = int(input("Exponente: "))

resultado = 1
contador = 0

while contador < exponente:
    resultado = resultado * base
    contador += 1

print(f"{base} elevado a {exponente} = {resultado:.2f}")