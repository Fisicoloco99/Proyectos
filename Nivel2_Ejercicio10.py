# =======================================================================================================================
# Ejercicio 10: Pedi una lista de numeros y solo anota los positivos
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
positivos = []
num1 = int(input("Escriba el numero de elementos deseados para lista"))
for i in range(num1):
    num2 = int(input('Escriba el numero'))
    if num2>0:
        positivos.append(num2)
    else:
        print('Escriba un numero positivo')

print(positivos)