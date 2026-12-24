# =======================================================================================================================
# Ejercicio 8: Crear un programa que encuentre la interseccion de listas
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
lista1 = []
lista2 = []
interseccion  = []
num1 = int(input('Escriba el numero de elementos deseados para lista1'))
num2 = int(input('Escriba el numero de elementos deseados para lista2'))
for i in range(num1):
    num3 = int(input('Escriba el numero'))
    lista1.append(num3)

for i in range(num2):
    num4 = int(input('Escriba el numero'))
    lista2.append(num4)

for k in lista1:
    if k in num2 and k not in interseccion:
        interseccion.append(k)

print(interseccion)