from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_establecimiento: str):
        self.nombre_establecimiento: str = nombre_establecimiento
        self.lista_productos: list = []
        self.lista_clientes: list = []

    def agregar_producto(self, nuevo_producto: Producto) -> None:
        self.lista_productos.append(nuevo_producto)

    def registrar_cliente(self, nuevo_cliente: Cliente) -> None:
        self.lista_clientes.append(nuevo_cliente)

    def mostrar_menu(self) -> None:
        print(f"\n--- MENÚ DE {self.nombre_establecimiento.upper()} ---")
        for producto in self.lista_productos:
            print(producto)

    def mostrar_clientes(self) -> None:
        print(f"\n--- CLIENTES REGISTRADOS EN EL SISTEMA ---")
        for cliente in self.lista_clientes:
            print(cliente)