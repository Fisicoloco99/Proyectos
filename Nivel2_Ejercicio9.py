# =======================================================================================================================
# Ejercicio 9: Crear una lista de numeros y separar de numeros pares y impares
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
pares = []
impares = []
num1 = int(input('Escriba el numero de elementos deseados para lista1'))
for i in range(num1):
    num2 = int(input('Escriba el numero'))
    if num2 %2==0:
        pares.append(num2)
    else:
        impares.append(num2)

print(pares)
print(impares)
