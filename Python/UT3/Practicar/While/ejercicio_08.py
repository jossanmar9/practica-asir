# Ejercicio 8
#
# Una persona se encuentra en el kilómetro 70 de una carretera, otra se encuentra en el km 150, los coches tienen sentido opuesto y tienen la misma velocidad. Realizar un programa para determinar en qué kilómetro de esa carretera se encontrarán.

# Escribe tu solución debajo:

coche_1 = 70
coche_2 = 150

while coche_1 != coche_2:
    coche_1 += 1
    coche_2 -= 1
print(coche_1)