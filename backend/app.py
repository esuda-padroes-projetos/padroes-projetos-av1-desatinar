from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from fachada import AvatarFachada

app = Flask(__name__)
CORS(app)

fachada = AvatarFachada()

@app.route('/avatares', methods=['GET'])
def get_avatares():
    avatares = fachada.listar_avatares()
    return jsonify(avatares)

if __name__ == '__main__':
    app.run(debug=True, port=5000)