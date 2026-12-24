# =======================================================================================================================
# Ejercicio 10: Crear un prpgrama que pida notas y calcule el promedio
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
lista_notas = []
notas = int(input('Cantidad de notas que desea agregar'))
for i in range(notas):
    agregar_nota = float(input('Agregar calicaciones:'))
    lista_notas.append(agregar_nota)

promedio  = sum(lista_notas)/len(lista_notas)
print(f"El promedio es {promedio}")