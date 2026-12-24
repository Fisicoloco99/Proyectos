# =======================================================================================================================
# Ejercicio 6:Pedi los numeros hasta que el usuario escriba "fin" y guarda la lista
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================

nombres = []
while True:
    nombre = input('Escriba un nombre')
    nombres.append(nombre)
    if nombre == "fin":
        nombres.remove("fin")
        print(nombres)
        break
    else:
        print('Nombre agregado a lista')