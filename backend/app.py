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

@app.route('/avatares', methods=['POST'])
def criar_avatar():
    prompt = request.json.get('prompt')
    if not prompt:
        return jsonify({"error": "Prompt é obrigatório"}), 400
    resultado = fachada.criar_avatar(prompt=prompt)
    return jsonify(resultado), 200 if resultado['success'] else 500

@app.route('/avatares/<int:id_avatar>', methods=['PUT'])
def editar_avatar(id_avatar):
    novo_prompt = request.json.get('prompt')
    if not novo_prompt:
        return jsonify({"success": False, "message": "Novo prompt é obrigatório"})
    
    resultado = fachada.editar_avatar(id_avatar=id_avatar, novo_prompt=novo_prompt)
    return jsonify(resultado), 200 if resultado['success'] else 400

@app.route('/avatares/<int:id_avatar>', methods=['DELETE'])
def deletar_avatar(id_avatar):
    resultado = fachada.deletar_avatar(id_avatar)
    return jsonify(resultado), 200 if resultado['success'] else 400


if __name__ == '__main__':
    app.run(debug=True, port=5000)