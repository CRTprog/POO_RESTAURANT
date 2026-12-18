# Modelo Producto: representa un plato, bebida o producto del restaurante.

class Producto:
    def __init__(self, nombre, precio, categoria, stock):
        # Atributos del producto
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock

    def hay_stock(self, cantidad=1):
        # Indica si hay suficientes unidades disponibles
        return self.stock >= cantidad

    def reducir_stock(self, cantidad):
        # Descuenta unidades vendidas del inventario
        self.stock -= cantidad

    def __str__(self):
        # Representación del objeto como texto
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} | Stock: {self.stock}"
