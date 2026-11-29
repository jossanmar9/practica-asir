# Ejercicio 13
#
# Una empresa quiere tener el registro de las horas que trabaja diariamente un empleado durante la semana (seis días) para determinar el total de éstas, así como el sueldo que recibirá por las horas trabajadas. Por tanto, deberás pedir por teclado cuantas horas ha trabajado cada día, así como a cuánto cobra la hora. El precio por hora es único.

# Escribe tu solución debajo:

sueldo_h = float(input("Introduce el sueldo por hora: "))
horas_totales = 0


for dia in range(1, 7):
    horas = float(input(f"Introduce las horas trabajadas el dia {dia}: "))
    horas_totales += horas
sueldo_total = sueldo_h * horas_totales
print(f"El sueldo total semanal son {sueldo_total:.2f}€ y el total de horas trabajadas es {horas_totales}")

