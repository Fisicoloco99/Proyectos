# Ejercicio 10: Crear una lista con 10 numeros aleatorios y encontrar el mayor, menor y el promedio
import random
numero_azar_1 = random.randint(1,100)
numero_azar_2 = random.randint(1,100)
numero_azar_3 = random.randint(1,100)
numero_azar_4 = random.randint(1,100)
numero_azar_5 = random.randint(1,100)
numero_azar_6 = random.randint(1,100)
numero_azar_7 = random.randint(1,100)
numero_azar_8 = random.randint(1,100)
numero_azar_9 = random.randint(1,100)
numero_azar_10 = random.randint(1,100)
lista_numeros = [numero_azar_1,numero_azar_2,numero_azar_3,numero_azar_4,numero_azar_5,numero_azar_6,numero_azar_7,numero_azar_8,numero_azar_9,numero_azar_10]
for i in lista_numeros:
    print(f"El numero es:{i}")

promedio = sum(lista_numeros)/len(lista_numeros)
print(f"El promedio es:{promedio}")

for j in lista_numeros:
    mayor =max(lista_numeros)
    menor = min(lista_numeros)
print(f"El mayor numero es {mayor} y el menor es {menor}")