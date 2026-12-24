# =======================================================================================================================
# Ejercicio 4:Escribir un programa que elimine el duplicado de una lista
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
lista = []
numero_rango = int(input('Escriba la cantidad de numeros: '))
for i in range(numero_rango):
    numero = int(input('Escribir el numero: '))
    lista.append(numero)

sin_duplicados = list(set(lista))
print(f"Lista sin duplicados: {sin_duplicados}")