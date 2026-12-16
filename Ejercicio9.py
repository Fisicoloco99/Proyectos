# ==============================================================================
#Ejercicio 9: Crear un juego de adivinar el numero donde el programa elige un numero aleatorio y el usuario tiene 5 intentos para adivinarlo. 
# Despues de cada intento ,decirle si el numero es mayor o menor
#
# Copyright © 2026 Nahuel Zanini
# Todos los derechos reservados.
# ==============================================================================
import random
print('-'*40)
print('ADIVINAR NUMERO')
print('-'*40)
numero_adivinar = random.randint(1,10)
cont = 0
while cont <5:
    numero_jugador = int(input('Escriba un numero NO decimal'))
    if numero_jugador == numero_adivinar:
        print('Ganaste')
        subopcion=input('Queres jugar otra partida?S/N')
        if subopcion =="S" or subopcion =='s':
            print('Nueva partida')
            continue
        elif subopcion =='N' or subopcion == 'n':
            print('Juego Terminado!')
            break
        else:
            print('Escriba alguna opcion valida')
    
    else:
        cont +=1
        if cont == 1:
            if numero_jugador<numero_adivinar:
                print('Muy cerca')
            else:
                print('Muy lejos')
        elif cont == 2:
            if numero_jugador<numero_adivinar:
                print('Muy cerca')
            else:
                print('Muy lejos')
        elif cont == 3:
            if numero_jugador<numero_adivinar:
                print('Muy cerca')
            else:
                print('Muy lejos')
        elif cont == 4:
            if numero_jugador<numero_adivinar:
                print('Muy cerca')
            else:
                print('Muy lejos')
        elif cont ==5:
            print('PERDISTE!')
            