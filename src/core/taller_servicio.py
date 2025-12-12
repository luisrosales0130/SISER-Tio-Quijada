from src.database.models import OrdenTrabajo, Repuesto, Vehiculo
import datetime

# --- Lógica de Negocio (Capa Core) ---

class TallerServicio:
    """
    Contiene la lógica de negocio principal para la gestión del taller.
    Interactúa con los modelos de datos pero no directamente con la base de datos.
    """

    def __init__(self, inventario_inicial=None):
        # En una app real, esto no existiría. Los datos vendrían de la capa de base de datos.
        # Lo usamos para simular un inventario.
        self.inventario = inventario_inicial if inventario_inicial else self._crear_inventario_demo()
        self.ordenes_trabajo = {}
        self.next_orden_id = 1

    def _crear_inventario_demo(self):
        return {
            "aceite_sintetico_5w30": Repuesto(id_repuesto=1, nombre="Aceite Sintético 5W30", fabricante="Mobil", precio=15.50, stock=50),
            "filtro_de_aire": Repuesto(id_repuesto=2, nombre="Filtro de Aire", fabricante="Bosch", precio=25.00, stock=30),
            "pastillas_de_freno": Repuesto(id_repuesto=3, nombre="Pastillas de Freno Delanteras", fabricante="Brembo", precio=75.00, stock=20),
        }

    def agendar_cita(self, vehiculo: Vehiculo, descripcion: str, fecha: datetime.date) -> OrdenTrabajo:
        """
        Agenda una nueva cita, creando una Orden de Trabajo.
        Valida que los datos de entrada sean correctos.
        """
        if not isinstance(vehiculo, Vehiculo):
            raise TypeError("El objeto 'vehiculo' no es válido.")
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción de la cita no puede estar vacía.")

        nueva_orden = OrdenTrabajo(
            id_orden=self.next_orden_id,
            vehiculo=vehiculo,
            descripcion=descripcion,
            fecha_recepcion=fecha
        )
        self.ordenes_trabajo[self.next_orden_id] = nueva_orden
        self.next_orden_id += 1
        print(f"INFO: Cita agendada con éxito. {nueva_orden}")
        return nueva_orden

    def consultar_stock(self, nombre_repuesto: str) -> int:
        """
        Consulta el stock disponible de un repuesto por su nombre.
        """
        repuesto = self.inventario.get(nombre_repuesto)
        if repuesto:
            print(f"INFO: Stock de '{nombre_repuesto}': {repuesto.stock} unidades.")
            return repuesto.stock
        else:
            print(f"WARN: Repuesto '{nombre_repuesto}' no encontrado en el inventario.")
            return 0

    def usar_repuestos(self, id_orden: int, repuestos_usados: list[tuple[str, int]]):
        """
        Asigna y descuenta repuestos del inventario para una orden de trabajo.
        `repuestos_usados` es una lista de tuplas: [('nombre_repuesto', cantidad), ...]
        """
        orden = self.ordenes_trabajo.get(id_orden)
        if not orden:
            raise ValueError(f"No se encontró la orden con ID {id_orden}.")

        for nombre_repuesto, cantidad in repuestos_usados:
            repuesto_en_stock = self.inventario.get(nombre_repuesto)
            if not repuesto_en_stock:
                raise ValueError(f"El repuesto '{nombre_repuesto}' no existe.")
            if repuesto_en_stock.stock < cantidad:
                raise ValueError(f"Stock insuficiente para '{nombre_repuesto}'. Disponible: {repuesto_en_stock.stock}, Requerido: {cantidad}.")

            # Descontar del stock
            repuesto_en_stock.stock -= cantidad
            # Añadir a la orden
            orden.repuestos_utilizados.append((repuesto_en_stock, cantidad))
            print(f"INFO: Se usaron {cantidad} de '{nombre_repuesto}'. Stock restante: {repuesto_en_stock.stock}")

        print(f"INFO: Repuestos actualizados para la orden {id_orden}.")
        return orden

    def calcular_total_orden(self, id_orden: int, costo_mano_obra: float) -> float:
        """
        Calcula el costo total de una orden de trabajo (repuestos + mano de obra).
        Valida que el costo de mano de obra sea válido.
        """
        if costo_mano_obra < 0:
            raise ValueError("El costo de mano de obra no puede ser negativo.")
        
        orden = self.ordenes_trabajo.get(id_orden)
        if not orden:
            raise ValueError(f"No se encontró la orden con ID {id_orden}.")

        costo_repuestos = sum(repuesto.precio * cantidad for repuesto, cantidad in orden.repuestos_utilizados)
        
        orden.costo_mano_obra = costo_mano_obra
        orden.costo_total = costo_repuestos + costo_mano_obra
        orden.estado = "Completada"

        print(f"INFO: Orden {id_orden} finalizada. Costo Repuestos: ${costo_repuestos:.2f}, Mano de Obra: ${costo_mano_obra:.2f}, Total: ${orden.costo_total:.2f}")
        return orden.costo_total

# --- Ejemplo de Uso ---
# Esto demuestra cómo se usaría la clase de servicio.
# En una aplicación real, esto sería llamado desde la capa de API (controladores).

if __name__ == '__main__':
    # 1. Inicializamos el servicio
    servicio = TallerServicio()

    # 2. Creamos un vehículo
    vehiculo_cliente = Vehiculo(placa="PCH-123", marca="Toyota", modelo="Corolla", anio=2020, propietario_nombre="Juan Pérez")

    # 3. Agendamos una cita para un cambio de aceite
    orden_1 = servicio.agendar_cita(
        vehiculo=vehiculo_cliente,
        descripcion="Cambio de aceite y filtro de aire",
        fecha=datetime.date.today()
    )

    # 4. Consultamos el stock de los repuestos que necesitamos
    servicio.consultar_stock("aceite_sintetico_5w30")
    servicio.consultar_stock("filtro_de_aire")

    # 5. Usamos los repuestos en la orden de trabajo
    try:
        servicio.usar_repuestos(
            id_orden=orden_1.id_orden,
            repuestos_usados=[
                ("aceite_sintetico_5w30", 5),
                ("filtro_de_aire", 1)
            ]
        )
    except ValueError as e:
        print(f"ERROR: {e}")

    # 6. Calculamos el total de la orden, añadiendo el costo de mano de obra
    costo_final = servicio.calcular_total_orden(id_orden=orden_1.id_orden, costo_mano_obra=50.00)

    print("\n--- Resumen Final de la Orden ---")
    print(f"Orden: {orden_1.id_orden}")
    print(f"Cliente: {orden_1.vehiculo.propietario_nombre}")
    print(f"Vehículo: {orden_1.vehiculo.marca} {orden_1.vehiculo.modelo} ({orden_1.vehiculo.placa})")
    print(f"Estado: {orden_1.estado}")
    print(f"Total: ${orden_1.costo_total:.2f}")