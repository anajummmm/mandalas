import psycopg2

# Faz a conexão com banco de dados :)
def conectar():
    con = psycopg2.connect(
        dbname='mandalas',
        user='postgres',
        password='1234',
        host='localhost',
        port=5432
    )
    return con