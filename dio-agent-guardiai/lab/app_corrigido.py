"""
LABORATÓRIO EDUCACIONAL DE APPSEC (VERSÃO MITIGADA COM CONSULTA PARAMETRIZADA)
Use esta versão após testar o arquivo vulnerável para pedir uma nova varredura
ao DIO Agent / GuardiAI e confirmar que o SQL Injection foi mitigado.
"""

import hashlib
import sqlite3


def gerar_hash(senha: str) -> str:
    """Gera hash SHA-256 simples apenas para demonstração didática."""
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


def inicializar_banco():
    """Cria um banco SQLite em memória com senha armazenada como hash."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
        ("admin", gerar_hash("senha_super_secreta")),
    )
    conexao.commit()
    return conexao


def login_seguro(conexao, username: str, password: str):
    """Realiza login usando consulta parametrizada para prevenir SQL Injection."""
    cursor = conexao.cursor()
    query = "SELECT id, username FROM usuarios WHERE username = ? AND password_hash = ?"
    cursor.execute(query, (username, gerar_hash(password)))
    return cursor.fetchone()


if __name__ == "__main__":
    conn = inicializar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = login_seguro(conn, usuario, senha)
    if resultado:
        print(f"Login bem-sucedido para: {resultado[1]}")
    else:
        print("Credenciais inválidas.")
    conn.close()
