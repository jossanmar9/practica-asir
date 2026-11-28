# Ejercicio 9
#
# Escribe un programa que pida el límite inferior y superior de un intervalo. Si el límite inferior es mayor que el superior lo tiene que volver a pedir. A continuación, se van introduciendo números hasta que introduzcamos el 0. Cuando termine el programa dará las siguientes informaciones:
#
#     La suma de los números que están dentro del intervalo (intervalo abierto).
#     Cuantos números están fuera del intervalo.
#     Se informa si hemos introducido algún número igual a los límites del intervalo.

# Escribe tu solución debajo:

intervalo_i = int(input("Límite inferior: "))
intervalo_s = int(input("Límite superior: "))

while intervalo_i > intervalo_s:
    intervalo_s = int(input("Límite superior: "))

print(f"El límite inferior es {intervalo_i} minetras que el superior es {intervalo_s}")

suma_dentro = 0          # acumulador: suma de los de dentro
fuera = 0                # contador: cuántos están fuera
igual_limite = False     # interruptor: ¿algún número igual a un límite?

# Patrón centinela: el primero antes del bucle
numero = int(input("Introduce un número (0 para terminar): "))

while numero != 0:
    if intervalo_i < numero < intervalo_s:
        suma_dentro += numero
    elif numero < intervalo_i or numero > intervalo_s:
        fuera += 1
    else:
        igual_limite = True

    # El siguiente, al final de cada vuelta
    numero = int(input("Introduce un número (0 para terminar): "))

print(f"Suma de los números dentro del intervalo: {suma_dentro}")
print(f"Números fuera del intervalo: {fuera}")

if igual_limite:
    print("Se ha introducido algún número igual a los límites")
else:
    print("No se ha introducido ningún número igual a los límites")