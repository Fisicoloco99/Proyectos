# =======================================================================================================================
# Ejercicio 3:Crear una lista de numeros y ordenarla de menor a mayor 
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
numeros = []
numero_para_numeros = int(input('Escriba la cantidad de numeros para la lista'))
for i in range(numero_para_numeros):
    numero = int(input('Escriba un numero para la lista'))
    numeros.append(numero)

ordenado = sorted(numeros)
print(f"Lista ordenada:{ordenado}")
