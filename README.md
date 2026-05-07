# 🎓 Sistema de Validación y Control de Estudiantes en Python

Este proyecto fue desarrollado en Python como práctica de estructuras de control, validaciones y manejo de listas y diccionarios.

El programa permite:

✅ Validar acceso según la edad del usuario  
✅ Mostrar un listado de estudiantes  
✅ Evaluar si cada estudiante aprobó o reprobó según su nota  

---

# 🚀 Tecnologías utilizadas

- Python 3
- Consola / Terminal
- Git y GitHub

---

# 📚 Conceptos aplicados

Este ejercicio pone en práctica los siguientes conceptos básicos de programación:

- Variables
- Entrada de datos con `input()`
- Conversión de datos con `int()`
- Condicionales `if / else`
- Listas
- Diccionarios
- Ciclos `for`
- f-strings

---

# 🧠 Explicación del código

## 1️⃣ Solicitud de edad

El programa solicita al usuario ingresar su edad:

```python
edad = int(input("Ingrese su edad: "))
```

- `input()` permite capturar datos desde teclado.
- `int()` convierte el valor ingresado a número entero.

---

## 2️⃣ Validación de acceso

Se utiliza una estructura condicional para validar si el usuario es mayor de edad:

```python
if edad >= 18:
    print("Acceso permitido")
else:
    print("Acceso denegado")
```

### ✔ Resultado:
- Si la edad es mayor o igual a 18 → acceso permitido.
- Si es menor → acceso denegado.

---

## 3️⃣ Lista de estudiantes

Se crea una lista con varios estudiantes utilizando diccionarios:

```python
estudiantes = [
    {"nombre": "Ana", "nota": 90},
    {"nombre": "Luis", "nota": 65}
]
```

Cada estudiante contiene:
- Nombre
- Nota

---

## 4️⃣ Recorrido y evaluación

El programa recorre cada estudiante usando un ciclo `for`:

```python
for estudiante in estudiantes:
```

Luego valida si aprobó o reprobó:

```python
if nota >= 70:
```

### ✔ Reglas:
- Nota mayor o igual a 70 → aprobado
- Nota menor a 70 → reprobado

---

# ▶️ Cómo ejecutar el proyecto

## 1. Clonar repositorio

```bash
git clone https://github.com/TU-USUARIO/sistema-validacion-python.git
```

---

## 2. Entrar a la carpeta

```bash
cd sistema-validacion-python
```

---

## 3. Ejecutar el programa

```bash
python main.py
```

---

# 💻 Ejemplo de ejecución

```bash
Sistema de validación
Ingrese su edad: 20

Acceso permitido

Listado de estudiantes:
Ana aprobó con nota 90
Luis reprobó con nota 65
Carlos aprobó con nota 80
María aprobó con nota 70
```

---

# 📌 Autor

Proyecto desarrollado como práctica educativa de Python 🚀
