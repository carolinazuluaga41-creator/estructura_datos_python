# Reto Módulo 1: Listas
# Programa sencillo para registrar notas de un aprendiz.

notas = []

notas.append(4.5)
notas.append(3.8)
notas.append(5.0)
notas.append(4.2)

print("Notas registradas:", notas)
print("Nota más alta:", max(notas))
print("Nota más baja:", min(notas))

promedio = sum(notas) / len(notas)
print("Promedio:", round(promedio, 2))

if promedio >= 3.5:
    print("Resultado: Aprendiz aprobado")
else:
    print("Resultado: Aprendiz no aprobado")
