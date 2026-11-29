# Ejercicio 15
#
# Una empresa les paga a sus empleados en base a las horas trabajadas durante la semana. Realizar un programa para determinar el sueldo semanal de cada uno de los N trabajadores y, además, calcular cuánto pagó la empresa por los N empleados en total.
#
# Pista: habrá que preguntar cuántos trabajadores tiene la empresa y cuánto es el sueldo por hora. Además, para cada trabajador, tendrás que preguntar cuántas horas trabaja a la semana para calcular su sueldo.

# Escribe tu solución debajo:

empleados = int(input("Intorduce el numeor de empleados:"))
sueldo_h = float(input("Introduce el sueldo por hora: "))
sueldo_total = 0

for empleado in range(1, empleados + 1):
    horas_t = 0
    for dias in range(1, 8):
        horas = int(input(f"Quantas horas has trabadjo el dia {dias}: "))
        horas_t += horas
    sueldo = sueldo_h * horas_t
    print(f"El sueldo del empleado {empleado} es {sueldo}€")
    sueldo_total += sueldo
print(f"El sueldo que ha pagaodo la empresa por los {empleados} trabajadores es {sueldo_total}€")
