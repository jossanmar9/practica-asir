# Ejercicio 12
#
# Realizar un programa para determinar cuánto ahorrará una persona en un año, si al final de cada mes deposita cantidades variables de dinero; además, se quiere saber cuánto lleva ahorrado cada mes.
#
# Pista: deberás pedir por teclado qué cantidad ha ahorrado en cada uno de los meses y deberás ir mostrando cuánto lleva ahorrado hasta el momento.

# Escribe tu solución debajo:

# Calcular ahorro en un año
ahorro_acum = 0.0

# Bucle para calcular el ahorro de cada mes
for mes in range(1, 13):
    ahorro_mes = float(input(f"¿Cuánto has ahorrado en el mes {mes}?: "))
    ahorro_acum += ahorro_mes
    print(f"En el mes {mes} llevas ahorrado {ahorro_acum:.2f} euros.")