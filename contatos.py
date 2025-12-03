from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify

def buscar_contatos_db():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        "SELECT marca_id, nome FROM marcas"
    )
    marcas = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(marcas)
