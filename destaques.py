from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify

def buscar_destaques_db():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        "SELECT destaque_id, titulo, descricao, produto_id FROM destaques"
    )
    destaques = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(destaques)