# La calculadora sencilla: Pide al usuario dos números. Muestra la suma, la resta, la multiplicación y la división.

# Escribe tu solución debajo:

numero_1 = float(input("Introduce el primer numero: "))
numero_2 = float(input("Introduce el segudo numero: "))

suma = numero_1 + numero_2
resta = numero_1 - numero_2
multiplicacio = numero_1 * numero_2
divisio = numero_1 / numero_2

print(f"La suma de {numero_1} i {numero_2} és {suma}")
print(f"La resta de {numero_1} i {numero_2} és {resta}")
print(f"La multiplicació de {numero_1} i {numero_2} és {multiplicacio}")
print(f"La divisió de {numero_1} i {numero_2} és {divisio}")
