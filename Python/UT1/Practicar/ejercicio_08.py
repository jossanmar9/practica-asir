# Ficha de alumno: Crea variables para nombre, edad, curso y nota media. Muestra una ficha con esa información.

# Escribe tu solución debajo:

nom = input("Escriu el teu nom: ")
cognom = input("Escriu els teus cognoms:")
edat = int(input("Escriu la teua edat: "))
curs = input("Escriu el curs: ")
nota = float(input("Escriu la nota mitja: "))

print(f"L'alumne {cognom}, {nom}, de {edat} anys d'edat que pertany al curs {curs}, te una nota mitja de {nota}")