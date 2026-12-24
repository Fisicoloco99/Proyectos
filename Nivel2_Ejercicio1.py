# =======================================================================================================================
# Ejercicio 1: Crear una lista con 10 numeros y mostrar el mayor y el menor
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
numeros = []
for i in range(10):
    numero=int(input('Escriba un numero para la lista de numeros'))
    numeros.append(numero)
    mayor = max(numeros)
    menor = min(numeros)
print(f"El mayor es:{mayor}")
print(f"El menor es:{menor}")