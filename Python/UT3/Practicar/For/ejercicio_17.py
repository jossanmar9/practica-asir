# Ejercicio 17
#
# Una empresa les paga a sus empleados en base a las horas trabajadas durante la semana. Para esto, se registran los días que trabajó y las horas de cada día. Realiza un programa para determinar el sueldo semanal de cada uno de los N trabajadores y además calcula cuánto pagó la empresa por los N empleados en total.
#
# Pista: habrá que preguntar cuántos trabajadores tiene la empresa y el sueldo por hora. Además, para cada trabajador tendrás que preguntar cuántos días ha trabajado y, para cada día, cuántas horas ha trabajado ese día. Utiliza un bucle anidado.

# Escribe tu solución debajo:


empleados = int(input("Intorduce el numeor de empleados:"))
sueldo_h = float(input("Introduce el sueldo por hora: "))
sueldo_total = 0

for empleado in range(1, empleados +1):
    horas_t = 0
    dias_t = int(input(f"Trabajador {empleado}, cuantos dias has trabajado: "))
    for dias in range(1, dias_t +1):
        horas = int(input(f"Trabajador {empleado}, cuantas horas has trabadjo el dia {dias}: "))
        horas_t += horas
    sueldo = sueldo_h * horas_t
    print(f"El sueldo del empleado {empleado} es {sueldo}€")
    sueldo_total += sueldo
print(f"El sueldo que ha pagaodo la empresa por los {empleados} trabajadores es {sueldo_total}€")