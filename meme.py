from flask import Flask, jsonify, request

app = Flask(__name__)

# dados fictícios para nossa API
alunos = [
    {"id": 1, "nome": "João", "idade": "17"},
    {"id": 2, "nome": "Rafael", "idade": "18"}
]

# rota inicial
@app.route("/")
def home():
    return "🚀 API de Alunos Funcionando!"

@app.route("/alunos", methods=["GET"])
def listar_dos_alunos():
    return jsonify(alunos)

@app.route("/alunos", methods=["POST"])
def adicionar_aluno():
    novo_aluno = request.get_json()
    novo_aluno.append(novo_aluno)
    return jsonify({"mensagem": "Aluno adicionado com sucesso!", "aluno novo": novo_aluno})

@app.route("/alunos/<int:id>", methods=["PUT"])
def atualizar_aluno(id):
    for aluno in alunos:
        if aluno["id"] == id:
            dados = request.get_json()
            aluno.update(dados)
            return jsonify({"mensagem": "Aluno autualizado com sucesso!", "nome": alunos})
    return jsonify({"erro": "Não foi possivel atualizar esse aluno!"}), 404

@app.route("/alunos/<int:id>", methods=["DELETE"])
def deletar_aluno(id):
    for aluno in alunos:
        if aluno["id"] == id:
            alunos.remove(aluno)
            return jsonify({"mensagem": "Aluno retirado!"})
    return jsonify({"erro": "Aluno não encontrato!"}), 404

if __name__ == "__main__":
    app.run(debug=True)