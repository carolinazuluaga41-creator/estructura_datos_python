# Módulo 2: Tuplas
# Una tupla guarda varios datos, pero no se puede modificar después de crearla.

persona = ("Kevin", 20, "Medellín")
print("Tupla persona:", persona)

print("Nombre:", persona[0])
print("Edad:", persona[1])
print("Ciudad:", persona[2])

# Desempaquetar una tupla
nombre, edad, ciudad = persona
print("Datos desempaquetados:", nombre, edad, ciudad)

# Recorrer una tupla
print("Recorrido de la tupla:")
for dato in persona:
    print("-", dato)
