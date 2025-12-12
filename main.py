from flask import Flask
from src.api.orders_controller import api_blueprint

app = Flask(__name__)

# Registrar blueprints
app.register_blueprint(api_blueprint, url_prefix='/api')

@app.route('/')
def index():
    return "Backend SISER Tio Quijada is running!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
