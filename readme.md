# Sistema básico de gestión de restaurante (POO en Python)

**Estudiante:** TEANGA PORTILLA JAIME RONALDO
**Asignatura:** Programación Orientada a Objetos – Semana 4

## Descripción del sistema
Aplicación de consola que simula la gestión básica de un restaurante. Permite crear productos (platos y bebidas), registrar clientes, asociar pedidos a los clientes controlando el stock y mostrar la información en consola. Usa clases, constructores `__init__()`, atributos, métodos y el método especial `__str__()`.

## Estructura del proyecto
```
restaurante_app/
├── modelos/
│   ├── producto.py     # Clase Producto
│   └── cliente.py      # Clase Cliente
├── servicios/
│   └── restaurante.py  # Clase Restaurante (lógica principal)
└── main.py             # Punto de arranque
README.md
```

- **modelos/producto.py:** representa un producto (nombre, precio, categoría, stock).
- **modelos/cliente.py:** representa un cliente y sus pedidos.
- **servicios/restaurante.py:** gestiona productos, clientes y pedidos.
- **main.py:** crea los objetos y ejecuta el sistema.

## Cómo ejecutar
```
cd restaurante_app
python main.py
```

## Reflexión: importancia de modularizar
Separar el software en módulos hace que el código sea más ordenado, fácil de leer y de mantener. Cada archivo tiene una única responsabilidad: los modelos representan los datos, el servicio gestiona las operaciones y `main.py` coordina la ejecución. Así, si hay que corregir o ampliar algo, se sabe exactamente dónde hacerlo sin afectar el resto del programa, y las clases pueden reutilizarse en otros proyectos.
