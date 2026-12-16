# ==============================================================================
#Ejercicio 8: imprimi todos los numeros primos entre 1 y 100
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
for numero in range(1, 101):
    if numero < 2:
        continue
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break
    if primo:
        print(numero)