# Sistema de Gestión de Restaurante - POO Semana 5

* **Nombre Completo del Estudiante:** Mayerli Melania Granda Quispe
* **Asignatura:** Programación Orientada a Objetos
* **Docente:** MSc. Kevin Bolívar Lascano Sánchezz
* **Semestre:** Nivel II
* **Paralelo:** F
* **Institución:** Universidad Estatal Amazónica

---

## 1. Descripción del Sistema
Este sistema modular en Python representa de forma básica la gestión interna del restaurante "El Buen Sabor". Permite registrar productos en el menú y controlar el ingreso de clientes mediante clases independientes, utilizando listas para el almacenamiento dinámico y garantizando la correcta aplicación de los tipos de datos requeridos por la asignatura.

---

## 2. Estructura del Proyecto
El proyecto sigue rigurosamente la distribución modular sugerida:
```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py       # Clase Producto (id, nombre, precio, categoría, disponibilidad)
│   └── cliente.py        # Clase Cliente (cédula, nombre, correo, mesa, reserva)
├── servicios/
│   ├── __init__.py
│   └── restaurante.py    # Servicio Restaurante (administración y métodos de recorrido)
└── main.py               # Punto de entrada principal e integración de objetos
```
---

## 3. Tipos de Datos Utilizados

*   **str (Texto):** Utilizado para nombres de productos, categorías, nombres de clientes, correos y cédulas.
*   **int (Entero):** Utilizado para los identificadores únicos (`id_producto`) y el número de mesa asignado al cliente (`numero_mesa`).
*   **float (Decimal):** Utilizado para el manejo preciso del precio de los platos del menú.
*   **bool (Lógico):** Utilizado para verificar estados lógicos como la disponibilidad del platillo (`disponible`) y si el comensal cuenta con reserva previa (`tiene_reserva`).
*   **list (Compuesto):** Implementado en la capa de servicios para resguardar las colecciones de objetos creados.

---

## 4. Reflexión sobre Buenas Prácticas

*   **Identificadores Descriptivos:** Usar variables explícitas facilita que cualquier programador entienda el propósito del código sin necesidad de explicaciones externas, mejorando la legibilidad.
*   **Tipos de Datos Adecuados:** Garantizan que los comportamientos lógicos (booleanos) y operaciones matemáticas (decimales) operen correctamente bajo las reglas del negocio del restaurante.
*   **Uso de Listas en Proyectos Modulares:** Permiten desacoplar los datos de la lógica de control, haciendo que el software sea robusto, organizado, fácil de mantener y con responsabilidades bien divididas entre carpetas.