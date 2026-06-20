
# Este modulo define la clase Producto, que representa un plato
# o bebida que el restaurante ofrece a sus clientes.
# modelos/producto.py
# Clase que representa un producto disponible en el restaurante
 
class Producto:
 
    def __init__(self, nombre, categoria, precio):
        # Atributos del producto
        self.nombre = nombre
        self.categoria = categoria  # Ej: "Plato principal", "Bebida", "Postre"
        self.precio = precio
 
    def mostrar_informacion(self):
        # Devuelve la información completa del producto
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f}"
 
    def __str__(self):
        # Representación breve del producto al usar print()
        return f"{self.nombre} - ${self.precio:.2f}"