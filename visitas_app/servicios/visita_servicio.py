# servicios/visita_servicio.py
from typing import List, Optional
from modelos.visitante import Visitante

class VisitaServicio:
    """Capa de lógica de negocio - contiene TODA la lógica CRUD"""
    
    def __init__(self):
        # Persistencia en memoria (lista)
        self.visitantes: List[Visitante] = []
        # Para búsqueda rápida por cédula
        self._cedula_index: dict[str, Visitante] = {}

    def registrar(self, cedula: str, nombre: str, motivo: str) -> tuple[bool, str]:
        """Registra un nuevo visitante"""
        if not cedula.strip() or not nombre.strip() or not motivo.strip():
            return False, "Todos los campos son obligatorios"

        if cedula in self._cedula_index:
            return False, f"La cédula {cedula} ya está registrada"

        nuevo = Visitante(cedula=cedula.strip(), 
                         nombre_completo=nombre.strip(), 
                         motivo_visita=motivo.strip())
        
        self.visitantes.append(nuevo)
        self._cedula_index[cedula] = nuevo
        
        return True, "Visitante registrado correctamente"

    def obtener_todos(self) -> List[Visitante]:
        """Devuelve la lista completa de visitantes"""
        return self.visitantes.copy()  # devolvemos copia para encapsulamiento

    def eliminar_por_cedula(self, cedula: str) -> tuple[bool, str]:
        """Elimina un visitante por cédula"""
        if cedula not in self._cedula_index:
            return False, f"No se encontró visitante con cédula {cedula}"

        visitante = self._cedula_index.pop(cedula)
        self.visitantes.remove(visitante)
        
        return True, "Visitante eliminado correctamente"

    def buscar_por_cedula(self, cedula: str) -> Optional[Visitante]:
        """Búsqueda rápida por cédula"""
        return self._cedula_index.get(cedula)