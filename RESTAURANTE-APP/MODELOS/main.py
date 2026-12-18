# Punto de arranque del programa.
# Aquí se crean los objetos y se ejecutan los métodos para demostrar el sistema.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Crear el restaurante
    restaurante = Restaurante("Sabores del Pacífico", "Av. 9 de Octubre, Guayaquil")

    # Crear productos
    p1 = Producto("Encebollado", 4.50, "Plato fuerte", 10)
    p2 = Producto("Ceviche de camarón", 6.00, "Entrada", 8)
    p3 = Producto("Jugo de naranja", 1.75, "Bebida", 20)

    # Agregar productos al servicio
    restaurante.agregar_producto(p1)
    restaurante.agregar_producto(p2)
    restaurante.agregar_producto(p3)

    # Crear clientes y registrarlos
    c1 = Cliente("María López", "0912345678", "0987654321")
    c2 = Cliente("Carlos Pérez", "0923456789", "0991234567")
    restaurante.registrar_cliente(c1)
    restaurante.registrar_cliente(c2)

    # Registrar pedidos
    restaurante.registrar_pedido(c1, p1, 2)
    restaurante.registrar_pedido(c1, p3)
    restaurante.registrar_pedido(c2, p2)

    # Mostrar información en consola
    print(restaurante)
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
