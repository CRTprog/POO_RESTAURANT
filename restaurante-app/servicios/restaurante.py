# Servicio Restaurante: gestiona las operaciones principales del sistema.

class Restaurante:
    def __init__(self, nombre, direccion):
        # Atributos del restaurante
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []  # Productos disponibles
        self.clientes = []   # Clientes registrados

    def agregar_producto(self, producto):
        # Registra un producto en el menú
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        # Registra un cliente en el sistema
        self.clientes.append(cliente)

    def registrar_pedido(self, cliente, producto, cantidad=1):
        # Asocia un producto a un cliente si hay stock suficiente
        if not producto.hay_stock(cantidad):
            print(f"  [!] Sin stock suficiente de {producto.nombre}")
            return False
        for _ in range(cantidad):
            cliente.agregar_pedido(producto)
        producto.reducir_stock(cantidad)
        return True

    def mostrar_productos(self):
        # Muestra todos los productos en consola
        print(f"\n--- Menú de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        # Muestra todos los clientes en consola
        print(f"\n--- Clientes registrados ---")
        for cliente in self.clientes:
            print(cliente)
            print(f"   Total consumido: ${cliente.total_consumido():.2f}")

    def __str__(self):
        return f"Restaurante {self.nombre} - {self.direccion} | Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
