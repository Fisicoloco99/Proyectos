# =======================================================================================================================
# Ejercicio 7: Crear un programa que una dos listas en una sola
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
lista1 = []
lista2 = []
numero1 = int(input('Escriba el numero de elementos de la lista 1'))
numero2 = int(input('Escriba el numero de elementos de la lista 2'))

for i in range(numero1):
    numero3 = int(input('Escriba el numero'))
    lista1.append(numero3)

for j in range(numero2):
    numero4 = int(input('Escriba el numero'))
    lista2.append(numero4)

lista3 = lista1 + lista2
print(lista3)