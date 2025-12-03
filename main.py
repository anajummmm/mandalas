from flask import Flask, request
from flask_cors import CORS
from produtos import buscar_produtos_db, excluir_produto_db, criar_produto_db, atualizar_produto_db
from categorias import buscar_categorias_db
from contatos import buscar_contatos_db
from destaques import buscar_destaques_db
from avaliacoes import buscar_avaliacoes_db
from usuarios import logar_usuario_db, criar_usuario_db

app = Flask(__name__)
CORS(app)

@app.route('/api')
def index():
    return 'Api rodando'

@app.route('/api/login', methods=['POST'])
def login():
    dados = request.get_json()
    email = dados.get('email')
    senha = dados.get('senha')
    logado = logar_usuario_db(email, senha)
    return logado

@app.route('/api/usuarios', methods=['POST'])
def criar_usuario():
    usuario = request.get_json()
    nome = usuario.get('nome')
    email = usuario.get('email')
    senha = usuario.get('senha')

    criar_usuario_db(nome, email, senha)

    return {
        'msg': 'Usuário cadastrado com sucesso!'
    }

@app.route('/api/contatos')
def get_contatos():
    lista_contatos = buscar_contatos_db()
    return lista_contatos

@app.route('/api/destaques')
def get_destaques():
    lista_destaques = buscar_destaques_db()
    return lista_destaques

@app.route('/api/avaliacoes')
def get_avaliacoes():
    lista_avaliacoes = buscar_avaliacoes_db()
    return lista_avaliacoes

@app.route('/api/categorias')
def get_categorias():
    lista_categorias = buscar_categorias_db()
    return lista_categorias

@app.route('/api/produtos')
def get_produtos():
    lista_produtos = buscar_produtos_db()
    return lista_produtos

@app.route('/api/produtos/<int:produto_id>', methods=['DELETE'])
def excluir_produto(produto_id):
    excluir_produto_db(produto_id)
    return {
        'msg': 'Produto excluído com sucesso'
    }

@app.route('/api/produtos', methods=['POST'])
def criar_produto():
    produto = request.get_json()
    nome = produto.get('nome')
    descricao = produto.get('descricao')
    preco = produto.get('preco')
    imagem_url = produto.get('imagem_url')
    categoria_id = produto.get('categoria_id')

    criar_produto_db(nome, descricao, preco, imagem_url, categoria_id)

    return {
        'msg': 'Produto cadastrado com sucesso!'
    }

@app.route('/api/produtos/<int:produto_id>', methods=['PUT'])
def atualizar_produto(produto_id):
    produto = request.get_json()
    nome = produto.get('nome')
    descricao = produto.get('descricao')
    preco = produto.get('preco')
    imagem_url = produto.get('imagem_url')
    categoria_id = produto.get('categoria_id')

    atualizar_produto_db(nome, descricao, preco, imagem_url,
                         categoria_id, produto_id)

    return {
        'msg': 'Produto atualizado com sucesso'
    }


if __name__ == '__main__':
    app.run(debug=True)
