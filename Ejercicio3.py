# ==============================================================================
#Ejercicio 3:Crear un conversor de temperaturas que pase de Celcius a Fahrenheit y viceversa. La formula es F=(C*9/5) + 32
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
print('-'*30)
print('CONVERSOR DE UNIDADES DE CELCIUS A FAHRENHEIT Y VICEVERSA')
print('-'*30)
print('Operaciones: 1.Convertir a Fahrenheit 2.Convertir a Celcius')
op =int(input('Escriba las opciones de forma numerica'))
if op==1:
    numero_celcius = float(input('Escriba lo grados en Celcius'))
    fahrenheit = (numero_celcius*9/5) + 32
    print(f"Los grados en Fahrenheit son:{fahrenheit}F")
elif op ==2:
    numero_fahrenheit = float(input('Escriba los grados en Fahrenheit'))
    celcius = (numero_fahrenheit -32) * 5/9
    print(f"Los grados en Celcius son:{celcius}C")
elif op ==" ":
    print('Escriba una opcion validad')
elif op !=1 or op !=2:
    print('Operacion invalida')
