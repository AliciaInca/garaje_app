import tkinter as tk
from tkinter import ttk
from modelos.vehiculo import Vehiculo
from servicios.garaje_servicio import GarajeServicio


class AppGaraje:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Garaje")

        self.servicio = GarajeServicio()

        # Labels
        tk.Label(root, text="Placa").grid(row=0, column=0)
        tk.Label(root, text="Marca").grid(row=1, column=0)
        tk.Label(root, text="Propietario").grid(row=2, column=0)

        # Entradas
        self.entrada_placa = tk.Entry(root)
        self.entrada_marca = tk.Entry(root)
        self.entrada_propietario = tk.Entry(root)

        self.entrada_placa.grid(row=0, column=1)
        self.entrada_marca.grid(row=1, column=1)
        self.entrada_propietario.grid(row=2, column=1)

        # Botones
        btn_agregar = tk.Button(root, text="Agregar Vehículo", command=self.agregar_vehiculo)
        btn_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar_campos)

        btn_agregar.grid(row=3, column=0)
        btn_limpiar.grid(row=3, column=1)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("Placa", "Marca", "Propietario"), show="headings")

        self.tabla.heading("Placa", text="Placa")
        self.tabla.heading("Marca", text="Marca")
        self.tabla.heading("Propietario", text="Propietario")

        self.tabla.grid(row=4, column=0, columnspan=2)

    def agregar_vehiculo(self):

        placa = self.entrada_placa.get()
        marca = self.entrada_marca.get()
        propietario = self.entrada_propietario.get()

        vehiculo = Vehiculo(placa, marca, propietario)

        self.servicio.agregar_vehiculo(vehiculo)

        self.tabla.insert("", "end", values=(placa, marca, propietario))

        self.limpiar_campos()

    def limpiar_campos(self):
        self.entrada_placa.delete(0, tk.END)
        self.entrada_marca.delete(0, tk.END)
        self.entrada_propietario.delete(0, tk.END)