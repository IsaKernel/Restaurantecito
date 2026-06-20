
# servicios/restaurante.py
# Clase que administra los productos y clientes del restaurante
 
class Restaurante:
 
    def __init__(self):
        # Listas internas para almacenar productos y clientes
        self.productos = []
        self.clientes = []
 
    def agregar_producto(self, producto):
        # Agrega un producto al sistema
        self.productos.append(producto)
 
    def agregar_cliente(self, cliente):
        # Agrega un cliente al sistema
        self.clientes.append(cliente)
 
    def mostrar_productos(self):
        # Muestra todos los productos registrados
        for producto in self.productos:
            print(producto)
 
    def mostrar_clientes(self):
        # Muestra todos los clientes registrados
        for cliente in self.clientes:
            print(cliente)