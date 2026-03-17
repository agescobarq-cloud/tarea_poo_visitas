# main.py
from servicios.visita_servicio import VisitaServicio
from ui.app_tkinter import AppVisitantes

if __name__ == "__main__":
    # Inyección de dependencias
    servicio = VisitaServicio()
    app = AppVisitantes(servicio)
    app.mainloop()