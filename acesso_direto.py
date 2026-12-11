"""Parte A — Acesso direto ao MariaDB com driver DB-API (mysql-connector-python).

1. Conecta com o usuário da aplicação (não root).
2. Insere 1 autor e 1 livro vinculado com SQL parametrizado, numa única transação.
3. Consulta livros + autor com INNER JOIN e imprime o resultado.
4. Mostra que um texto malicioso é tratado como dado, não como SQL.
"""
import mysql.connector
from mysql.connector import Error

from config import DB_CONFIG

# Placeholders %s: o driver envia os valores separados do comando SQL.
SQL_INSERIR_AUTOR = "INSERT INTO autores (nome, nacionalidade) VALUES (%s, %s)"
SQL_INSERIR_LIVRO = "INSERT INTO livros (titulo, ano, autor_id) VALUES (%s, %s, %s)"

SQL_LIVROS_COM_AUTOR = """
    SELECT l.id, l.titulo, l.ano, a.nome AS autor
    FROM livros AS l
    INNER JOIN autores AS a ON a.id = l.autor_id
    ORDER BY l.id
"""

SQL_BUSCAR_POR_AUTOR = """
    SELECT l.titulo, a.nome
    FROM livros AS l
    INNER JOIN autores AS a ON a.id = l.autor_id
    WHERE a.nome = %s
"""


def inserir_autor_e_livro(conn, nome, nacionalidade, titulo, ano):
    """Insere autor e livro na mesma transação (tudo ou nada)."""
    cursor = conn.cursor()
    try:
        cursor.execute(SQL_INSERIR_AUTOR, (nome, nacionalidade))
        autor_id = cursor.lastrowid  # id gerado pelo AUTO_INCREMENT
        cursor.execute(SQL_INSERIR_LIVRO, (titulo, ano, autor_id))
        livro_id = cursor.lastrowid
        conn.commit()
        return autor_id, livro_id
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()


def listar_livros_com_autor(conn):
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(SQL_LIVROS_COM_AUTOR)
        return cursor.fetchall()
    finally:
        cursor.close()


def buscar_por_autor(conn, nome):
    cursor = conn.cursor()
    try:
        cursor.execute(SQL_BUSCAR_POR_AUTOR, (nome,))
        return cursor.fetchall()
    finally:
        cursor.close()


def main():
    conn = mysql.connector.connect(**DB_CONFIG)
    try:
        versao = conn.server_info.removeprefix("5.5.5-")  # prefixo legado do MariaDB
        print(f"Conectado ao MariaDB {versao} como '{DB_CONFIG['user']}'\n")

        autor_id, livro_id = inserir_autor_e_livro(
            conn,
            nome="Graciliano Ramos",
            nacionalidade="Brasileira",
            titulo="Vidas Secas",
            ano=1938,
        )
        print(f"Inserido: autor id={autor_id}, livro id={livro_id}\n")

        print("Livros com autor (INNER JOIN):")
        print(f"{'ID':>3} | {'Título':<34} | {'Ano':>4} | Autor")
        print("-" * 70)
        for linha in listar_livros_com_autor(conn):
            print(f"{linha['id']:>3} | {linha['titulo']:<34} | {linha['ano']:>4} | {linha['autor']}")

        # Proteção contra SQL Injection: a entrada maliciosa vira um literal.
        entrada_maliciosa = "x' OR '1'='1"
        resultado = buscar_por_autor(conn, entrada_maliciosa)
        print(f"\nBusca por autor = {entrada_maliciosa!r} -> {len(resultado)} linha(s)")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
