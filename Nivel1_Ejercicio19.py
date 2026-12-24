# =======================================================================================================================
# Ejercicio 19:Crear unprograma que convierta una temperatura de Celcius a Fahrenheit
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
print("#"*30)
print('CONVERSOR DE TEMPERATURAS')
print("#"*30)
print(f"1.Celcius | 2.Fahrenheit")
op = int(input('Escriba su opcion'))
if op ==1:
    Celcius = float(input('Escriba la temperatura en grados Celcius'))
    Fahrenheit = (Celcius*9/5) +32
    print(f"La temperatura de Celcius a Fahrenheit:{Fahrenheit}")
elif op ==2:
    Fahrenheit = float(input('Escriba la temperatura en grados Fahrenheit'))
    Celcius = (Fahrenheit-32)*5/9
    print(f"La temperatura de Fahrenheit a Celcius:{Celcius}")
else:
    print('Opcion invalida')