# Ejercicio 18
#
# Hacer un programa que muestre un cronometro, indicando las horas, minutos y segundos.
#
# Pista: existe la función time.sleep(1) del módulo time con la que puedes retardar la ejecución de un programa 1 segundo. Utiliza bucles anidados.

# Escribe tu solución debajo:

import time

for hora in range(24):     
    for minuto in range(60):       
        for segundo in range(60):           
            print(f"{hora:02}:{minuto:02}:{segundo:02}")  # Muestra la hora en formato HH:MM:SS          
            time.sleep(1) 