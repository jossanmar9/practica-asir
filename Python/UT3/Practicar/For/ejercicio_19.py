# Ejercicio 19
#
# Crea un programa que modifique el ejercicio 16 para que muestre las tablas de multiplicar sin mostrar los resultados que sean múltiplos de 3. Utiliza la palabra clave continue.

# Escribe tu solución debajo:

for numero in range(1,6):
    print("--------------------")
    print(f"La tabla de multiplicar del {numero} es :")
    print("--------------------")
    for multiplica in range(1,11):
        resultado = numero * multiplica
        if resultado % 3 == 0:
            continue
        print(f"{numero} X {multiplica} = {resultado}")
        