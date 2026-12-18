# Modelo Cliente: representa a una persona que realiza un pedido en el restaurante.

class Cliente:
    def __init__(self, nombre, cedula, telefono):
        # Atributos del cliente
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono
        self.pedidos = []  # Lista de productos que ha pedido

    def agregar_pedido(self, producto):
        # Guarda un producto en el historial de pedidos del cliente
        self.pedidos.append(producto)

    def total_consumido(self):
        # Suma el precio de todos los productos pedidos
        total = 0
        for producto in self.pedidos:
            total += producto.precio
        return total

    def __str__(self):
        # Representación del objeto como texto
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Tel: {self.telefono} | Pedidos: {len(self.pedidos)}"
