from psycopg2.extras import RealDictCursor
from conexao import conectar
from flask import jsonify

def buscar_produtos_db():
    conn = conectar()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(
        """
        SELECT 
            p.produto_id, p.nome, p.descricao, 
            p.preco, p.imagem_url, 
            c.nome AS categoria_nome
        FROM 
            produtos AS p
        JOIN categorias AS c
        ON c.categoria_id = p.categoria_id
        """
    )
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(produtos)

def excluir_produto_db(produto_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produtos WHERE produto_id =%s", (produto_id,))
    conn.commit()
    cursor.close()
    conn.close()

def criar_produto_db(nome, descricao, preco, imagem_url, categoria_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
            INSERT INTO produtos (
                nome, descricao, preco, imagem_url, categoria_id
            ) VALUES (%s,%s,%s,%s,%s)
        """,
        (nome, descricao, preco, imagem_url, categoria_id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def atualizar_produto_db(nome, descricao, preco, imagem_url,
                         categoria_id, produto_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE 
            produtos 
            SET 
                nome=%s, descricao=%s, preco=%s,
                imagem_url=%s, categoria_id=%s  
            WHERE
                produto_id=%s      
        """,
        (nome, descricao, preco, imagem_url,
         categoria_id, produto_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
