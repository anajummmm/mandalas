from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify

def buscar_avaliacoes_db():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        """
        SELECT 
            a.avaliacao_id, a.nome_cliente, a.nota, 
            a.comentario, a.data, 
            p.nome AS produto_nome
        FROM 
            avaliacoes AS a
        JOIN produtos AS p
        ON p.produto_id = a.produto_id
        """
    )
    avaliacoes = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(avaliacoes)

def excluir_avaliacao_db(avaliacao_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM avaliacoes WHERE avaliacao_id =%s", (avaliacao_id,))
    conn.commit()
    cursor.close()
    conn.close()

def criar_avaliacao_db(nome_cliente, nota, comentario, produto_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
            INSERT INTO avaliacoes (
                nome_cliente, nota, comentario, produto_id
            ) VALUES (%s,%s,%s,%s)
        """,
        (nome_cliente, nota, comentario, produto_id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def atualizar_avaliacao_db(nome_cliente, nota, comentario,
                           produto_id, avaliacao_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE 
            avaliacoes 
            SET 
                nome_cliente=%s, nota=%s, comentario=%s,
                produto_id=%s  
            WHERE
                avaliacao_id=%s      
        """,
        (nome_cliente, nota, comentario,
         produto_id, avaliacao_id)
    )
    conn.commit()
    cursor.close()
    conn.close()