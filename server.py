from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # permite que o React acesse o back-end

@app.route("/api/hello", methods=["GET"])
def hello():
    return jsonify({"message": "Olá, Adriel! Seu site React está falando com o Python 😄"})

@app.route("/api/enviar", methods=["POST"])
def receber_dado():
    data = request.get_json()
    nome = data.get("nome")
    return jsonify({"resposta": f"Prazer te conhecer, {nome}!"})

if __name__ == "__main__":
    app.run(debug=True)
