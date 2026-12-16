# ==============================================================================
# Ejercicio 4: Perdir la edad de una persona y decidir si es un niño (0-12) , adolescente (13-17), adulto (18-64) o anciano (65+)
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
print('-'*30)
print('Escriba su edad')
print('-'*30)

edad = int(input('Ingrese su edad'))
if edad in range(0,13):
    print('Usted es un niño')
elif edad in range(13,19):
    print('Usted es un adolescente')
elif edad in range(19,65):
    print('Usted es un adulto')
else:
    print('Usted es una anciano')
    