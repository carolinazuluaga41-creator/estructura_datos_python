# Módulo 3: Diccionarios
# Un diccionario guarda datos con clave y valor.

aprendiz = {
    "nombre": "Kevin",
    "programa": "Programación",
    "edad": 20
}

print("Diccionario inicial:", aprendiz)
print("Nombre:", aprendiz["nombre"])

# Agregar nuevo dato
aprendiz["ciudad"] = "Medellín"
print("Después de agregar ciudad:", aprendiz)

# Modificar dato
aprendiz["edad"] = 21
print("Después de modificar edad:", aprendiz)

# Recorrer diccionario
print("Datos del aprendiz:")
for clave, valor in aprendiz.items():
    print(clave, ":", valor)
