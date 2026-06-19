from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear productos
producto1 = Producto("Pizza", 8, "Comida")
producto2 = Producto("Jugo Natural", 3, "Bebida")

# Crear clientes
cliente1 = Cliente("Ana Torres", "0991234567")
cliente2 = Cliente("Luis Pérez", "0981112233")

# Crear restaurante
restaurante = Restaurante()

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
print("=== PRODUCTOS REGISTRADOS ===")
restaurante.mostrar_productos()

print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()