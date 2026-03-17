# Semana 14 tarea poo visitas
# Registro de Visitantes – Aplicación CRUD Modular con Tkinter

Aplicación de escritorio desarrollada en **Python** con **Tkinter** para gestionar el registro de visitantes en una oficina. Implementa las operaciones básicas **CRUD** (Create, Read, Update no incluido, Delete) con persistencia en memoria.

El proyecto sigue estrictamente una **arquitectura limpia por capas** (Model – Service – UI), demostrando:

- Separación de responsabilidades
- Inyección de dependencias
- Encapsulamiento de datos
- Programación Orientada a Objetos (POO)

## Características principales

- Registrar nuevo visitante (cédula, nombre completo, motivo de visita)
- Visualizar lista de visitantes en tabla dinámica (`ttk.Treeview`)
- Eliminar visitante seleccionado (con confirmación)
- Validación de campos obligatorios y duplicidad de cédula
- Limpieza automática de formulario tras registrar o eliminar
- Mensajes de retroalimentación con `messagebox`
- Interfaz intuitiva y responsive (tamaño fijo)

## Tecnologías utilizadas

- Python 3.8+
- Tkinter (biblioteca estándar para interfaces gráficas)
- dataclasses (para definición limpia del modelo)
- typing (para mejor legibilidad y mantenimiento)

**No se utilizan librerías externas.**

## Estructura del proyecto

visitas_app/
├── main.py                     # Punto de entrada – inicia la aplicación
├── modelos/
│   └── visitante.py            # Clase de dominio (modelo Visitante)
├── servicios/
│   └── visita_servicio.py      # Lógica de negocio – CRUD completo
└── ui/
└── app_tkinter.py          # Capa de presentación – interfaz gráfica