# ==============================================================================
#Ejercicio 2: Pedir dos numeros al usuario y mostrar los resultados de todas las operaciones matematicas posibles
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================

num1 = float(input('Escriba un numero en decimales'))
num2 = float(input('Escriba otro numero en decimales'))
print('-'*30)
print('CALCULADORA')
print('-'*30)
print('Escoja una de las siguientes operaciones:')
print('+ , - , * , /')
op = input('Escriba la operacion')
if op == '+':
    print('Operacion SUMA')
    num3 = num1 + num2
    print(f"El resultado es:{num3}")
elif op == '-':
    print('Operacion RESTA')
    num4 = num2 - num1
    print(f"El resultado es:{num4}")
elif op =='*':
    print('Operacion NULTIPLICACION')
    num5 = num1 * num2
    print(f"El resultado es:{num5}")
elif op =='/':
    if num2 !=0:
        num6 = num1/num2
        print(f"El resultado es:{num6}")
    else:
        print('No se divide por cero')
elif op == "":
    print('Escriba alguna operacion')  
