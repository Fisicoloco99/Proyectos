# =======================================================================================================================
# Ejercicio 7: Crear un programa que pida tres numeros y muestre el mayor
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
num1 = int(input('Escriba el numero'))
num2 = int(input('Escriba otro numero'))
num3 = int(input('Escriba otro numero'))

if num1 >num2 and num1 >num3:
    print(f"El numero {num1} es el mayor")
elif num2 >num1 and num2 >num3:
    print(f"El numero {num2} es el mayor")
elif num3 >num2 and num3 >num1:
    print(f"El numero {num3} es el mayor")