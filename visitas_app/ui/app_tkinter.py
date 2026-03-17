# ui/app_tkinter.py
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from servicios.visita_servicio import VisitaServicio
from modelos.visitante import Visitante

class AppVisitantes(tk.Tk):
    """Capa de presentación / Interfaz gráfica"""
    
    def __init__(self, servicio: VisitaServicio):
        super().__init__()
        self.servicio = servicio
        self.title("Registro de Visitantes - Oficina")
        self.geometry("780x520")
        self.resizable(False, False)
        
        self._crear_widgets()
        self._actualizar_tabla()

    def _crear_widgets(self):
        # ----------------- FRAME FORMULARIO -----------------
        frame_form = tk.LabelFrame(self, text="Registrar Visitante", padx=10, pady=10)
        frame_form.pack(fill="x", padx=10, pady=5)

        # Cédula
        tk.Label(frame_form, text="Cédula:").grid(row=0, column=0, sticky="e", pady=5)
        self.entry_cedula = tk.Entry(frame_form, width=25)
        self.entry_cedula.grid(row=0, column=1, sticky="w", padx=5)

        # Nombre
        tk.Label(frame_form, text="Nombre completo:").grid(row=1, column=0, sticky="e", pady=5)
        self.entry_nombre = tk.Entry(frame_form, width=40)
        self.entry_nombre.grid(row=1, column=1, sticky="w", padx=5)

        # Motivo
        tk.Label(frame_form, text="Motivo visita:").grid(row=2, column=0, sticky="e", pady=5)
        self.entry_motivo = tk.Entry(frame_form, width=40)
        self.entry_motivo.grid(row=2, column=1, sticky="w", padx=5)

        # ----------------- BOTONES -----------------
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Registrar", command=self.registrar,
                 width=15, bg="#4CAF50", fg="white").pack(side="left", padx=10)
        
        tk.Button(frame_botones, text="Eliminar seleccionado", command=self.eliminar,
                 width=20, bg="#f44336", fg="white").pack(side="left", padx=10)
        
        tk.Button(frame_botones, text="Limpiar campos", command=self.limpiar_form,
                 width=15).pack(side="left", padx=10)

        # ----------------- TABLA -----------------
        frame_tabla = tk.LabelFrame(self, text="Visitantes registrados", padx=10, pady=10)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)

        columnas = ("Cédula", "Nombre completo", "Motivo de visita")
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=12)
        
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=240, anchor="w")

        self.tree.pack(fill="both", expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Evento de selección
        self.tree.bind("<<TreeviewSelect>>", self._al_seleccionar_fila)

    def registrar(self):
        cedula = self.entry_cedula.get()
        nombre = self.entry_nombre.get()
        motivo = self.entry_motivo.get()

        exito, mensaje = self.servicio.registrar(cedula, nombre, motivo)
        
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self._actualizar_tabla()
            self.limpiar_form()
        else:
            messagebox.showwarning("Atención", mensaje)

    def eliminar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona un visitante para eliminar")
            return

        item = self.tree.item(seleccion[0])
        cedula = item["values"][0]

        if messagebox.askyesno("Confirmar", f"¿Eliminar al visitante con cédula {cedula}?"):
            exito, mensaje = self.servicio.eliminar_por_cedula(cedula)
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self._actualizar_tabla()
                self.limpiar_form()
            else:
                messagebox.showerror("Error", mensaje)

    def limpiar_form(self):
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_motivo.delete(0, tk.END)
        self.entry_cedula.focus()

    def _actualizar_tabla(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Cargar datos actuales
        for visitante in self.servicio.obtener_todos():
            self.tree.insert("", tk.END, values=visitante.to_tuple())

    def _al_seleccionar_fila(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            self.limpiar_form()
            return

        item = self.tree.item(seleccion[0])
        valores = item["values"]

        self.limpiar_form()
        self.entry_cedula.insert(0, valores[0])
        self.entry_nombre.insert(0, valores[1])
        self.entry_motivo.insert(0, valores[2])
        
        # Opcional: deshabilitar cédula si quieres evitar duplicados accidentales
        # self.entry_cedula.config(state="disabled")