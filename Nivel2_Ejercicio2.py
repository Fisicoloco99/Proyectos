# =======================================================================================================================
# Ejercicio 2: Pedir 5 numeros, guardarlos en una lista y calcular el promedio
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
numeros = []
for i in range(5):
    numero = int(input('Escriba un numero para la lista'))
    numeros.append(numero)
    promedio= sum(numeros)/len(numeros)
print(f"El promedio de los numeros es:{promedio}")