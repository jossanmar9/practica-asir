# EXTRA
#
# Realizar un programa con un ejemplo de menú, donde podemos escoger las distintas opciones hasta que seleccionamos la opción de “Salir”.

# Escribe tu solución debajo:

print("Bienvenido al programa, elige una opción.")
print("-------------------------------")

opcion = 0

while opcion != "5":
    print("----------------------")
    print("1. Añadir")
    print("2. Buscar")
    print("3. Modificar")
    print("4. Eliminar")
    print("5. Salir")
    print("----------------------")
    opcion = input("Escoge una opción: ")
    if opcion == "1":
        print("Añadir entrada")
    elif opcion == "2":
        print("Buscar entrada")
    elif opcion == "3":
        print("Modificar entrada")
    elif opcion == "4":
        print("Eliminar entrada")
    elif opcion == "5":
        print("Salida")
    else:
        print("Opción no contemplada")
