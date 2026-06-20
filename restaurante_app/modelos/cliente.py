
# modelos/cliente.py
# Clase que representa a un cliente del restaurante
 
class Cliente:
 
    def __init__(self, nombre, mesa):
        # Atributos del cliente
        self.nombre = nombre
        self.mesa = mesa  # Número de mesa asignada
 
    def mostrar_informacion(self):
        # Devuelve la información del cliente
        return f"Cliente: {self.nombre} | Mesa: {self.mesa}"
 
    def __str__(self):
        # Representación breve del cliente al usar print()
        return f"{self.nombre} (Mesa {self.mesa})"
 