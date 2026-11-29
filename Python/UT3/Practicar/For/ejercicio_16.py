# Ejercicio 16
#
# Realiza un programa que muestre la tabla de multiplicar de los números 1,2,3,4 y 5. Utiliza un bucle anidado.

# Escribe tu solución debajo:



for numero in range(1,6):
    print(f"La table de multiplicar del {numero} es :")
    for multiplica in range(1,11):
        resultado = numero * multiplica
        print(f"{numero} X {multiplica} = {resultado}")