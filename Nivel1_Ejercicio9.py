# =======================================================================================================================
# Ejercicio 9: Pedir un numero y mostrar la tabla de multiplicar del 1 al 10
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================

numero = int(input('Escriba el numero'))
for n in range(11):
    print(f" {numero}x {n} = {numero*n}")