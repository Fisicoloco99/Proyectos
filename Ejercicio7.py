# ==============================================================================
# Ejercicio 7: crear un programa que pida numeros al usuario hasta que ingrese el 0 y muestre su suma total
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
suma_total = 0
while True:
    numero_azar = int(input('Escriba un numero'))
    if numero_azar != 0:
        suma_total += numero_azar
    elif numero_azar == 0:
        print(suma_total)
        break
