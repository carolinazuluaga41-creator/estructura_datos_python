# Reto Módulo 3: Diccionarios
# Crear un inventario sencillo usando diccionarios.

inventario = {
    "camisas": 10,
    "pantalones": 5,
    "gorras": 8
}

print("Inventario inicial:", inventario)

# Agregar producto
inventario["zapatos"] = 4

# Actualizar cantidad
inventario["camisas"] = inventario["camisas"] + 3

# Mostrar inventario
print("Inventario actualizado:")
for producto, cantidad in inventario.items():
    print(f"{producto}: {cantidad} unidades")

# Total de unidades
total = sum(inventario.values())
print("Total de unidades en inventario:", total)
