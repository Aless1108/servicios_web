from flask import Flask
from flask_restful import Api, Resource

# Creamos el objeto principal de Flask
app = Flask(__name__)

# Creamos el objeto API y le pasamos la app
api = Api(app)

# -------------------------------
# Recurso de ejemplo en /hola
# -------------------------------
class HolaMUndo(Resource):
    def get(self):
        return {'hola': 'mundo'}

# -------------------------------
# Recurso raíz en /
# -------------------------------
class Home(Resource):
    def get(self):
        return {'mensaje': 'Bienvenido a mi API Flask'}

# -------------------------------
# Registro de recursos en la API
# -------------------------------
api.add_resource(HolaMUndo, '/hola')
api.add_resource(Home, '/')

# -------------------------------
# Ejecutamos la aplicación
# -------------------------------
if __name__ == "__main__":
    app.run(port=5000, debug=True)
    




