# =======================================================================================================================
# Ejercicio 17:Escribir un programa que determine si una palabra es un paliendro 
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================


frase = input('Escriba su frase')
invertido = frase[::-1]
if frase == invertido:
    print(f"Es palindromo: {invertido}")
else:
    print('NO es un palindromo')