# Reto Módulo 2: Tuplas
# Guardar información fija de productos usando tuplas.

producto1 = ("Camisa", 45000, "Disponible")
producto2 = ("Jean", 90000, "Agotado")
producto3 = ("Gorra", 30000, "Disponible")

productos = (producto1, producto2, producto3)

print("Listado de productos:")
for producto in productos:
    nombre, precio, estado = producto
    print(f"Producto: {nombre} | Precio: ${precio} | Estado: {estado}")
