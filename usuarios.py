import hashlib

from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify


def buscar_usuarios_db():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(usuarios)


def excluir_usuario_db(usuario_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE usuario_id = %s", (usuario_id,))
    conn.commit()
    cursor.close()
    conn.close()


def criar_usuario_db(nome, email, senha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO usuarios (nome, email, senha) 
        VALUES (%s, %s, %s)
        """,
        (nome, email, senha)
    )
    conn.commit()
    cursor.close()
    conn.close()


def atualizar_usuario_db(nome, email, senha, usuario_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE usuarios 
        SET nome = %s, email = %s, senha = %s
        WHERE usuario_id = %s
        """,
        (nome, email, senha, usuario_id)
    )
    conn.commit()
    cursor.close()
    conn.close()


def logar_usuario_db(email, senha):
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        "SELECT * FROM usuarios WHERE email = %s",
        (email,)
    )
    usuario = cursor.fetchone()
    cursor.close()
    conn.close()

    if not usuario:
        print('Não encontrei o usuário')
        return jsonify({
            'logado': False
        })

    senha_md5 = hashlib.md5(senha.encode()).hexdigest()

    if senha_md5 == usuario['senha']:
        return {
            'logado': True
        }
    else:
        return {
            'logado': False
        }