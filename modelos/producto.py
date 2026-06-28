class Producto:
    """Clase que representa un plato o bebida del restaurante."""

    def __init__(self, id_producto: int, nombre: str, precio: float, categoria: str, disponible: bool):
        self.id_producto: int = id_producto
        self.nombre: str = nombre
        self.precio: float = precio
        self.categoria: str = categoria
        self.disponible: bool = disponible  

    def __str__(self) -> str:
        estado_stock = "Disponible" if self.disponible else "Agotado"
        return f"[{self.id_producto}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | Estado: {estado_stock}"