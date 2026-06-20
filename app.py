#importações de framework
from flask import Flask, jsonify, request
from flask_cors import CORS

#criar o app
app = Flask(__name__)

#habilitar o CORS
CORS(app)

produtos = [
    {
        "id": 1,
        "nome": "Notebook Gamer",
        "preco": 4000
    },
    {
        "id": 2,
        "nome": "Cadeira Gamer",
        "preco": 300
    },
    {
        "id": 3,
        "nome": "Monitor",
        "preco": 800
    }
]

#criar uma rota
@app.route('/listar', methods=['GET'])
def exibirProdutos():
    return jsonify(produtos)

#criar rota de Post criar
@app.route('/criar', methods=['POST'])
def criarProduto():
    produtoNovo = request.get_json()
    produtos.append(produtoNovo)
    return jsonify(produtos),201

#criar uma rota e o metodo PUT
@app.route('/atualizar/<int:id>', methods=['PUT'])
def atualizarProdutos(id):
    dados = request.get_json()
    for produto in produtos:
        if produto['id'] == id:
            produto['preco'] = dados['preco']
            return jsonify(dados)

    return jsonify({"mensagem":"ID não encontrado"}),404

#criar uma rota e o metodo DELETE
@app.route('/apagar/<int:id>', methods=['DELETE'])
def apagarProduto(id):
    for produto in produtos:
        if produto['id'] == id:
            produtos.remove(produto)
            return jsonify({"mensagem":"Produto apagado com sucesso"})

    return jsonify({"mensagem":"ID nao encontrado"}),404


#rodar o programa
if __name__ == '__main__':
    app.run(port=8000, host="0.0.0.0",debug=True)