# =======================================================================================================================
# Ejercicio 15:Crear un programa que pida una palabra y que cuente cuantas vocales hay
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
palabra = input('Escriba la frase')
vocales = []
for letra in palabra:
    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra =="u" or letra == "A" or letra == "E" or letra == "I" or letra == "O" or letra =="U":
        vocales.append(letra)
    else:
        None
print(f"Tiene {len(vocales)} vocales")