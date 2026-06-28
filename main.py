from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def ejecutar_sistema():
    mi_restaurante = Restaurante("El Buen Sabor")
    
    print("----------- SISTEMA DE GESTIÓN DE RESTAURANTE YUMIT -----------")
    
    plato1 = Producto(1, "Encebollado Mixto", 3.50, "Plato Fuerte", True)
    plato2 = Producto(2, "Ceviche de Camarón", 2.00, "Plato Fuerte", True)
    bebida1 = Producto(3, "Jugos Naturales", 1.50, "Bebida", True)
    
    cliente1 = Cliente("210052858545", "Vicky Hernandez", "vickyfernandez@estudiante.com", 4, True)
    cliente2 = Cliente("210052858545", "Jeick Vera", "jeickvera@estudiante.com", 2, False)
    
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)
    
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)
    
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()
    
    print("\n----------- Ejecución Finalizada con Éxito -----------")

if __name__ == "__main__":
    ejecutar_sistema()