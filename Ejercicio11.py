#Ejercicio 11: Pedir al usuario que ingrese nombres hasta que escriba "fin" y guardarlos en una lista. Despues mostrar la lista ordenada alfabeticamente
lista_nombres = []
print('Ingrese nombres')
print('Si ingresa la palabra fin se termina') 

while True:
    op = input('Ingrese nombre')
    if op == 'fin':
        print(lista_nombres)
        break
    else:
        lista_nombres.append(op)