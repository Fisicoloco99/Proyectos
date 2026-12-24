# =======================================================================================================================
# Ejercicio 12:Pedi un numero y calcula su factorial
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
import math

print(math.factorial(5))  # 120
print(math.factorial(0))  # 1

def factorial2(numero):
    if numero == 0:
        return 1
    resultado = 1
    cont = 1
    while cont <= numero:
        resultado *=cont
        cont +=1
    return resultado

print(factorial2(3))
