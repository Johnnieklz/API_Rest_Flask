from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de dados em memória (só para teste)
alunos = [
    {"id": 1, "nome": "Maria"},
    {"id": 2, "nome": "Joao"}
]

# Rota inicial
@app.route('/')
def home():
    return jsonify({"mensagem": "API Flask funcionando!"})

# Listar alunos (GET)
@app.route('/alunos', methods=['GET'])
def get_alunos():
    return jsonify(alunos)

# Buscar aluno por ID (GET)
@app.route('/alunos/<int:id>', methods=['GET'])
def get_aluno(id):
    aluno = next((a for a in alunos if a["id"] == id), None)
    if aluno:
        return jsonify(aluno)
    return jsonify({"erro": "Aluno não encontrado"}), 404

# Criar novo aluno (POST)
@app.route('/alunos', methods=['POST'])
def add_aluno():
    novo = request.json
    novo["id"] = len(alunos) + 1
    alunos.append(novo)
    return jsonify(novo), 201

# Atualizar aluno (PUT)
@app.route('/alunos/<int:id>', methods=['PUT'])
def update_aluno(id):
    aluno = next((a for a in alunos if a["id"] == id), None)
    if aluno:
        dados = request.json
        aluno["nome"] = dados.get("nome", aluno["nome"])
        return jsonify(aluno)
    return jsonify({"erro": "Aluno não encontrado"}), 404

# Deletar aluno (DELETE)
@app.route('/alunos/<int:id>', methods=['DELETE'])
def delete_aluno(id):
    global alunos
    alunos = [a for a in alunos if a["id"] != id]
    return jsonify({"mensagem": "Aluno removido"})


if __name__ == '__main__':
    app.run(debug=True)
