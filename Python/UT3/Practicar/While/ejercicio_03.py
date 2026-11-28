# Ejercicio 3
#
# Realizar un programa que pida números (se pedirá por teclado la cantidad de números a introducir). El programa debe informar de cuantos números introducidos son mayores que 0, menores que 0 e iguales a 0.

# Escribe tu solución debajo:

cantidad = int(input("Cantidad de numeros: "))

contador = 0
contador_p = 0
contador_n = 0
contador_z = 0

while  contador < cantidad:
    numero = int(input("Escribe un número: "))
    if numero > 0:
        contador_p += 1
        contador += 1
    elif numero < 0:
        contador_n += 1
        contador += 1
    else:
        contador_z += 1
        contador += 1

print(f"Mayores que 0: {contador_p}")
print(f"Menores que 0: {contador_n}")
print(f"Iguales a 0: {contador_z}")