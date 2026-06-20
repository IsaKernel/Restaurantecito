# main.py
# Punto de arranque del sistema de  "Kasabe SCSM".
# Aqui se crean los objetos y se ejecutan los metodos necesarios para demostrar el funcionamiento del sistema.

# main.py
# Punto de arranque del sistema de gestión del restaurante
 
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante
 
# Crear objetos Producto
producto1 = Producto("Fritada", "Plato principal", 12.50)
producto2 = Producto("Guayusa", "Bebida", 3.00)
producto3 = Producto("Mani confitado", "Postre", 4.50)
 
# Crear objetos Cliente
cliente1 = Cliente("Sabrina Cueva", 3)
cliente2 = Cliente("Sebastián Morillo", 7)
 
# Crear el objeto restaurante (servicio principal)
restaurante = Restaurante()
 
# Agregar productos y clientes al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
 
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)
 
# Mostrar la información registrada
print("=== MENÚ ===")
restaurante.mostrar_productos()
 
print("\n=== CLIENTES EN EL RESTAURANTE ===")
restaurante.mostrar_clientes()