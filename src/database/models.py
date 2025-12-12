# Este archivo contendrá los modelos de la base de datos.
# Por ejemplo, si usaras un ORM como SQLAlchemy, las clases irían aquí.

class Vehiculo:
    # Ejemplo de cómo podría ser un modelo
    def __init__(self, id, placa, marca, modelo):
        self.id = id
        self.placa = placa
        self.marca = marca
        self.modelo = modelo

class Repuesto:
    def __init__(self, id, nombre, precio, stock):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

class OrdenTrabajo:
    def __init__(self, id, vehiculo_id, descripcion, fecha):
        self.id = id
        self.vehiculo_id = vehiculo_id
        self.descripcion = descripcion
        self.fecha = fecha
