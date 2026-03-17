# modelos/visitante.py
from dataclasses import dataclass

@dataclass
class Visitante:
    """Clase que representa a un visitante (capa de modelo/dominio)"""
    cedula: str
    nombre_completo: str
    motivo_visita: str

    def to_tuple(self) -> tuple:
        """Convierte el objeto a una tupla para mostrar en Treeview"""
        return (self.cedula, self.nombre_completo, self.motivo_visita)

    def __str__(self):
        return f"{self.cedula} - {self.nombre_completo}"