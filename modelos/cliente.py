class Cliente:
    """Clase que representa a un cliente en el sistema."""

    def __init__(self, cedula: str, nombre: str, correo: str, numero_mesa: int, tiene_reserva: bool):
        self.cedula: str = cedula
        self.nombre: str = nombre
        self.correo: str = correo
        self.numero_mesa: int = numero_mesa      
        self.tiene_reserva: bool = tiene_reserva  

    def __str__(self) -> str:
        reserva_status = "Con Reserva" if self.tiene_reserva else "Sin Reserva"
        return f"Cliente: {self.nombre} | C.I: {self.cedula} | Mesa: {self.numero_mesa} | {reserva_status}"