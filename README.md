# 🍽️ Sistema de Gestión de Restaurante

> **Materia:** Programación Orientada a Objetos  
> **Semana:** 4 — Características de la POO  
> **Estudiante:** [Tu nombre completo aquí]  

---

## 📋 Descripción del sistema

Este proyecto implementa un **sistema básico de gestión de restaurante** utilizando Programación Orientada a Objetos en Python. El sistema permite registrar los productos disponibles en el menú y los clientes atendidos, mostrando esa información de forma organizada en consola.

El objetivo principal no es construir una aplicación completa, sino demostrar la correcta organización de un proyecto en módulos, la separación de responsabilidades y la comunicación entre archivos mediante importaciones.

---

## 🗂️ Estructura del proyecto
restaurante_app/

├── modelos/

│   ├── producto.py

│   └── cliente.py

├── servicios/

│   └── restaurante.py

└── main.py
| Archivo | Ubicación | Responsabilidad |
|---|---|---|
| `producto.py` | `modelos/` | Define la clase `Producto`, que representa un ítem del menú |
| `cliente.py` | `modelos/` | Define la clase `Cliente`, que representa a una persona atendida |
| `restaurante.py` | `servicios/` | Define la clase `Restaurante`, que administra productos y clientes |
| `main.py` | raíz | Punto de arranque: importa clases, crea objetos y ejecuta el programa |

---

## 🧱 Clases implementadas

### `Producto` — `modelos/producto.py`

Representa un plato, bebida o postre disponible en el restaurante.

| Elemento | Tipo | Descripción |
|---|---|---|
| `nombre` | Atributo | Nombre del producto |
| `categoria` | Atributo | Categoría del producto (Plato principal, Bebida, Postre) |
| `precio` | Atributo | Precio del producto en dólares |
| `mostrar_informacion()` | Método | Devuelve la información completa del producto |
| `__str__()` | Método especial | Representación breve usada al imprimir el objeto |

---

### `Cliente` — `modelos/cliente.py`

Representa a una persona que está siendo atendida en el restaurante.

| Elemento | Tipo | Descripción |
|---|---|---|
| `nombre` | Atributo | Nombre completo del cliente |
| `mesa` | Atributo | Número de mesa asignada |
| `mostrar_informacion()` | Método | Devuelve la información completa del cliente |
| `__str__()` | Método especial | Representación breve usada al imprimir el objeto |

---

### `Restaurante` — `servicios/restaurante.py`

Administra las colecciones de productos y clientes del sistema.

| Elemento | Tipo | Descripción |
|---|---|---|
| `productos` | Atributo | Lista interna de objetos `Producto` |
| `clientes` | Atributo | Lista interna de objetos `Cliente` |
| `agregar_producto(producto)` | Método | Agrega un producto a la lista |
| `agregar_cliente(cliente)` | Método | Agrega un cliente a la lista |
| `mostrar_productos()` | Método | Imprime todos los productos registrados |
| `mostrar_clientes()` | Método | Imprime todos los clientes registrados |

---

## 🔗 Flujo de ejecución
main.py

│

├── Importa Producto    ──→  modelos/producto.py

├── Importa Cliente     ──→  modelos/cliente.py

└── Importa Restaurante ──→  servicios/restaurante.py

│

├── Crea objetos Producto  (producto1, producto2, producto3)

├── Crea objetos Cliente   (cliente1, cliente2)

├── Crea objeto Restaurante

├── Agrega productos y clientes al restaurante

└── Muestra la información registrada en consola
## 💡 Reflexión sobre la modularidad
Cuando se empieza a programar, la tentación natural es escribir todo en un solo archivo: funciona, se ejecuta y resuelve el problema. Sin embargo, a medida que el sistema crece, ese archivo único se vuelve difícil de entender, de corregir y de ampliar. La modularidad existe precisamente para evitar ese problema.

Dividir el proyecto en módulos no es solo una cuestión de orden sobre estética. Es una decisión de diseño que tiene consecuencias reales: si se necesita modificar cómo se representa un producto, se edita únicamente `producto.py` sin tocar nada más. Si se quiere agregar una nueva operación al sistema, se trabaja en `restaurante.py` sin afectar los modelos. Cada parte cumple su función y no interfiere con las demás.

Este proyecto de restaurante es sencillo, pero su estructura ya refleja una forma profesional de pensar el software. Los modelos representan lo que existe en el problema, el servicio representa lo que se puede hacer con ello, y `main.py` representa cómo se pone todo en marcha. Esa separación de responsabilidades es la misma que se aplica en sistemas mucho más complejos.

> *"Un programa bien organizado no es el que hace más cosas, sino el que permite seguir creciendo sin perder claridad."*

