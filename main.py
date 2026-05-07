# Reto final: Sistema de validación de acceso y estudiantes aprobados

print("Sistema de validación")

# 1. Solicitar edad
edad = int(input("Ingrese su edad: "))

# 2. Validar acceso
if edad >= 18:
    print("Acceso permitido")
else:
    print("Acceso denegado")

print("\nListado de estudiantes:")

# 3. Lista de estudiantes
estudiantes = [
    {"nombre": "Ana", "nota": 90},
    {"nombre": "Luis", "nota": 65},
    {"nombre": "Carlos", "nota": 80},
    {"nombre": "María", "nota": 70}
]

# 4. Recorrer lista y mostrar aprobados/reprobados
for estudiante in estudiantes:
    nombre = estudiante["nombre"]
    nota = estudiante["nota"]

    if nota >= 70:
        print(f"{nombre} aprobó con nota {nota}")
    else:
        print(f"{nombre} reprobó con nota {nota}")
