# Ejercicio 14
#
# Una persona adquirió un producto para pagar en 10 meses. El primer mes pagó 10 €, el segundo 20 €, el tercero 40 € y así sucesivamente. Es decir, cada mes el pago se dobla. Realizar un programa para determinar cuánto debe pagar mensualmente y el total de lo que pagó después de los 10 meses.

# Escribe tu solución debajo:


pagado = 0
pago = 10

for mes in range(1, 11):
    print(f"El mes {mes} has pagado {pago}")
    pagado += pago
    pago = pago * 2
print(f"El total pagado es {pagado}")