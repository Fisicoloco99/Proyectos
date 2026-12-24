# =======================================================================================================================
# Ejercicio 20: Escribir un programa que calcule el IMC(Indice de Masa Corporal)
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ======================================================================================================================
peso = float(input('Escriba su peso en kg: '))
altura = float(input('Escriba su altura en metros: '))

imc = peso / (altura ** 2)
print(f"Su IMC es: {imc:.2f}")