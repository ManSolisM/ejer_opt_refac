

# Práctica: Optimización de Código en Python


# 1. Análisis de código


# 1.1 ¿Qué hace? Suma todos los elementos de la lista e imprime el resultado (15).

# 1.2 Problemas de estilo
#No hay espacios alrededor del = en las asignaciones (total=0, numeros=[...])
#Usar range(len(...)) es innecesario cuando solo quieres los valores
#total = total + numeros[i] puede simplificarse con +=

#Original (con problemas de estilo)
#numeros=[1,2,3,4,5]
#total=0
#for i in range(len(numeros)):
#    total=total+numeros[i]
#print(total)

# Versión mejorada
numeros = [1, 2, 3, 4, 5]
total = sum(numeros)
print("1. Suma:", total)  # 15




# 2. Refactorización

# Original
#lista=[10,20,30,40]
#for i in range(len(lista)):
#    print(lista[i])

# Refactorizado (más pythonico)
print("\n2. Refactorización:")
lista = [10, 20, 30, 40]
for numero in lista:
    print(numero)


# 3. Optimización de código

# Original
#pares=[]
#for i in range(1,101):
#    if i%2==0:
#        pares.append(i)

# Optimizado con list comprehension
pares = [i for i in range(2, 101, 2)]
print(pares)




# 4. Análisis de complejidad

# Complejidad: O(n²) = por cada elemento se recorre toda la lista de nuevo.

# ¿Por qué puede ser problemático? =Si la lista tiene 1,000 elementos, se ejecutan 1,000,000 de iteraciones. 
# Crece de forma cuadrática y puede volverse muy lento con listas grandes.

#¿Cómo evitarlo? Depende del problema. Si solo necesitas pares únicos puedes usar itertools.
#combinations, y si puedes resolver el problema con un solo recorrido,
# usa un diccionario o conjunto (set) para buscar en O(1):



#for i in lista:
#    for j in lista:
#        print(i, j)

# Alternativa más eficiente usando itertools:

from itertools import combinations

print("\n4. Combinaciones sin repetición (evita doble for):")
lista_ejemplo = [1, 2, 3]
for i, j in combinations(lista_ejemplo, 2):
    print(i, j)





# 5. Ultimo ejercicio 


#Lista que tenemos que analizar: [5, 10, 15, 20, 25]

numeros = [5, 10, 15, 20, 25]


def calcular_promedio(lista):
    return sum(lista) / len(lista)


def encontrar_maximo(lista):
    return max(lista)


def encontrar_minimo(lista):
    return min(lista)


# Uso
print("Promedio:", calcular_promedio(numeros))   # 15.0
print("Máximo:", encontrar_maximo(numeros))      # 25
print("Mínimo:", encontrar_minimo(numeros))      # 5