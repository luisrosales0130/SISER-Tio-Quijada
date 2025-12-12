from flask import Blueprint, jsonify, request
from src.core.taller_servicio import TallerServicio
from src.database.models import Vehiculo
import datetime

# Define the blueprint
api_blueprint = Blueprint('api', __name__)

# --- Instancia del Servicio ---
# En una aplicación real, esto se manejaría con inyección de dependencias.
# Para este ejemplo, creamos una instancia global.
servicio = TallerServicio()

@api_blueprint.route('/agendar', methods=['POST'])
def agendar_cita_api():
    """
    Endpoint para agendar una nueva cita.
    Espera un JSON con datos del vehículo y la descripción.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Cuerpo de la petición vacío"}), 400

    try:
        # Sanitización simple: eliminar espacios en blanco al inicio y al final
        placa = data.get('placa', '').strip()
        marca = data.get('marca', '').strip()
        modelo = data.get('modelo', '').strip()
        propietario = data.get('propietario', '').strip()
        descripcion = data.get('descripcion', '').strip()
        
        vehiculo = Vehiculo(
            placa=placa,
            marca=marca,
            modelo=modelo,
            anio=int(data['anio']),
            propietario_nombre=propietario
        )
        
        orden = servicio.agendar_cita(
            vehiculo=vehiculo,
            descripcion=descripcion,
            fecha=datetime.date.today()
        )
        
        return jsonify({
            "mensaje": "Cita agendada con éxito",
            "orden_id": orden.id_orden,
            "estado": orden.estado
        }), 201
    except (ValueError, KeyError, TypeError) as e:
        return jsonify({"error": f"Datos inválidos o faltantes: {e}"}), 400

@api_blueprint.route('/stock/<nombre_repuesto>', methods=['GET'])
def consultar_stock_api(nombre_repuesto: str):
    """
    Endpoint para consultar el stock de un repuesto.
    """
    stock = servicio.consultar_stock(nombre_repuesto)
    if stock > 0:
        return jsonify({"repuesto": nombre_repuesto, "stock": stock})
    else:
        return jsonify({"error": f"Repuesto '{nombre_repuesto}' no encontrado o sin stock"}), 404

@api_blueprint.route('/orden/<int:id_orden>/total', methods=['POST'])
def calcular_total_api(id_orden: int):
    """
    Endpoint para finalizar una orden y calcular su total.
    """
    data = request.get_json()
    if not data or 'costo_mano_obra' not in data:
        return jsonify({"error": "Se requiere 'costo_mano_obra' en el cuerpo de la petición"}), 400
    
    try:
        costo_mano_obra = float(data['costo_mano_obra'])

        # Opcionalmente, se podrían añadir repuestos aquí antes de calcular el total
        if 'repuestos_usados' in data:
            # Validar que repuestos_usados sea una lista
            if not isinstance(data['repuestos_usados'], list):
                raise ValueError("El campo 'repuestos_usados' debe ser una lista de tuplas.")
            servicio.usar_repuestos(id_orden, [tuple(item) for item in data['repuestos_usados']])

        total = servicio.calcular_total_orden(id_orden, costo_mano_obra)
        orden = servicio.ordenes_trabajo[id_orden]
        
        return jsonify({
            "mensaje": "Orden finalizada",
            "orden_id": orden.id_orden,
            "costo_total": total
        })
    except ValueError as e:
        # Errores de validación (ej. costo negativo, orden no encontrada)
        return jsonify({"error": str(e)}), 400
    except (KeyError, TypeError) as e:
        # Errores en la estructura del JSON
        return jsonify({"error": f"Datos inválidos o faltantes en la petición: {e}"}), 400