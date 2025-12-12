import datetime

# --- Modelos de Datos ---
# Representan las tablas en la base de datos. En una aplicación real,
# esto sería manejado por un ORM como SQLAlchemy.

class Vehiculo:
    def __init__(self, placa, marca, modelo, anio, propietario_nombre):
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.propietario_nombre = propietario_nombre

class Repuesto:
    def __init__(self, id_repuesto, nombre, fabricante, precio, stock):
        self.id_repuesto = id_repuesto
        self.nombre = nombre
        self.fabricante = fabricante
        self.precio = precio
        self.stock = stock

class OrdenTrabajo:
    def __init__(self, id_orden, vehiculo, descripcion, fecha_recepcion):
        self.id_orden = id_orden
        self.vehiculo = vehiculo
        self.descripcion = descripcion
        self.fecha_recepcion = fecha_recepcion
        self.estado = "Pendiente"  # Estados: Pendiente, En_Progreso, Completada, Cancelada
        self.repuestos_utilizados = []  # Lista de tuplas (Repuesto, cantidad)
        self.costo_mano_obra = 0.0
        self.costo_total = 0.0

    def __repr__(self):
        return f"<OrdenTrabajo ID: {self.id_orden}, Vehículo: {self.vehiculo.placa}, Estado: {self.estado}>"