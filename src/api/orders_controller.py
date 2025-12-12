from flask import Blueprint, jsonify

# Define the blueprint
api_blueprint = Blueprint('api', __name__)

@api_blueprint.route('/orders', methods=['GET'])
def get_orders():
    # Placeholder response
    return jsonify([{"id": 1, "description": "Sample Order"}])
