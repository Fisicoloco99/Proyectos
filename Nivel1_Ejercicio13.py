# =======================================================================================================================
# Ejercicio 13:Crear un programa que genere los primeros N numeros de Fibonacci
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
def fibonacci(n):
    if n == 0:
        return 0
    if n==1:
        return 1
    print(n)
    return fibonacci(n-1) + fibonacci(n-2)


print(fibonacci(6))
