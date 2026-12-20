"""
LABORATÓRIO EDUCACIONAL DE APPSEC (CÓDIGO INTENCIONALMENTE VULNERÁVEL)
Use este arquivo apenas em ambiente local de estudos para testar a análise
do DIO Agent / GuardiAI sobre SQL Injection e sua mitigação.
"""

import sqlite3


def inicializar_banco():
    """Cria um banco SQLite em memória com um usuário de teste."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES ('admin', 'senha_super_secreta')"
    )
    conexao.commit()
    return conexao


def login_vulneravel(conexao, username, password):
    """Realiza login montando a consulta SQL por concatenação direta (VULNERÁVEL)."""
    cursor = conexao.cursor()
    query = (
        "SELECT id, username FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    conn = inicializar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = login_vulneravel(conn, usuario, senha)
    if resultado:
        print(f"Login bem-sucedido para: {resultado[1]}")
    else:
        print("Credenciais inválidas.")
    conn.close()
