# Reto Módulo 5: Comprehensions
# Crear listas y diccionarios usando comprehensions.

numeros = list(range(1, 11))
print("Números:", numeros)

pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]
cuadrados = [n ** 2 for n in numeros]

print("Pares:", pares)
print("Impares:", impares)
print("Cuadrados:", cuadrados)

diccionario_cuadrados = {n: n ** 2 for n in numeros}
print("Diccionario de cuadrados:", diccionario_cuadrados)
