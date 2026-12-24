# =======================================================================================================================
# Ejercicio 2: Pedir dos numeros y mostrar sus operaciones suma, resta, division y multiplicacion
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================

num1 = float(input('Escriba un numero'))
num2 = float(input('Escriba otro numero'))

print(f"El resultado de la suma es {num1+num2}")
print(f"El resultado de la resta es {num1-num2}")
print(f"El resultado de la multiplicacion es {num1*num2}")
if num2 !=0:
    print(f"El resultado de la division es {num1/num2}")
else:
    print('No se divide por cero!Intente otro numero')
