# ==============================================================================
#Ejercicio 6: Hcer un validador de contraseña que verifique que tenga la menos 8 caracteres,una mayuscula y un numero
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
print('='*40)
print('VALIDADOR DE CONTRASEÑA')
print('='*40)
contraseña = input('Escriba una contraseña')
#Debo crear unas variables banderas para que me las cuente
tiene_mayuscula = False
tiene_minuscula= False
tiene_numero = False
tiene_simbolos = False
# Esto es para el tamaño
tamaño = len(contraseña)
for a in contraseña:
    if a.islower():
        tiene_minuscula = True
    elif a.isupper():
        tiene_mayuscula = True
    elif a.isdigit():
        tiene_numero = True
    elif a.isascii():
        tiene_simbolos = True
        print('Tiene simbolos')
    else:
        print('NO cumple los requisitos')
if tamaño <8:
    print('La contraseña NO cumple los requisitos')
elif tamaño >=8 and tiene_minuscula and tiene_mayuscula and tiene_numero and not tiene_simbolos:
    print('La contraseña cumple los requisitos')
    print(f"Su contraseña es {contraseña}")
else:
    print('Intente de nuevo!')
    
