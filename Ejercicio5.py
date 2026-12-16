# ==============================================================================
#Ejercicio 5:crear un programa que pida tres  numeros y muestre cual es el mayor
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
numero1 = int(input('Escriba un numero NO decimal'))
numero2 = int(input('Escriba otro numero NO decimal'))
numero3 = int(input('Escriba otro numero NO decimal'))
if numero1 > numero2 and numero1>numero3:
    print(f"El numero mayor es:{numero1}")
elif numero2 >numero1 and numero2 >numero3:
    print(f"El numero mayor es:{numero2}")
elif numero3>numero1 and numero2<numero3:
    print(f"El numero mayor es: {numero3}")
else:
    print('Error!')