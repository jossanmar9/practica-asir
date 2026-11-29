# Ejercicio 10
#
# Crea un programa que permita adivinar un número. La aplicación genera un número aleatorio del 1 al 100 (utiliza la librería random). A continuación, va pidiendo números y va respondiendo si el número a adivinar es mayor o menor que el introducido, además de los intentos que te quedan (tienes 10 intentos para acertarlo). El programa termina cuando se acierta el número (además te dice en cuantos intentos lo has acertado), si se llega al límite de intentos te muestra el número que había generado.

# Escribe tu solución debajo:

import random

numero = random.randint(1, 100)

intentos = 0
intentos_totales = 10

while intentos < intentos_totales:
    pedido = int(input("Escribe un número del 1 al 100, solo tienes 10 intentos: "))
    if pedido < numero:
        print("El número que buscas es mayor")
        intentos += 1
        totales = intentos_totales - intentos
        print(f"Te quedan {totales} intentos ")
    elif pedido > numero:
        print("El númeor que buscas es menor")
        intentos += 1
        totales = intentos_totales - intentos
        print(f"Te quedan {totales} intentos ")
    elif pedido == numero:
        print("El número es correcto")
        intentos += 1
        print(f"Enhorabuena, has acertado el número en {intentos} intentos")
        break
else:
    print(f"Has agotado el número de intentos, el número era {numero}")
    