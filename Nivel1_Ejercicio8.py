# =======================================================================================================================
# Ejercicio 8:Crear un programa que determine si un año es bisiesto 
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================

año = int(input('Escriba el año'))
if (año % 4==0) or (año%400==0) and(año %100 !=0):
    print('Es un año bisiesto!')
else:
    print('NO es un año bisiesto!')