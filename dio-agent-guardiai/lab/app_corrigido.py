"""
LABORATÓRIO EDUCACIONAL DE APPSEC (VERSÃO MITIGADA)
Usa consulta parametrizada para prevenir SQL Injection e PBKDF2 com salt
aleatório + comparação em tempo constante para armazenamento seguro de senha.
"""

import hashlib
import hmac
import os
import sqlite3


ITERACOES_PBKDF2 = 100_000


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> str:
    """Gera hash PBKDF2-HMAC-SHA256 com salt aleatório no formato 'salt_hex:hash_hex'."""
    if salt is None:
        salt = os.urandom(16)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return f"{salt.hex()}:{derivado.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Valida a senha comparando hashes em tempo constante."""
    salt_hex, hash_hex = hash_armazenado.split(":", 1)
    salt = bytes.fromhex(salt_hex)
    esperado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    ).hex()
    return hmac.compare_digest(esperado, hash_hex)


def inicializar_banco():
    """Cria um banco SQLite em memória com senha protegida por PBKDF2 + salt."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
        ("admin", gerar_hash_senha("senha_super_secreta")),
    )
    conexao.commit()
    return conexao


def login_seguro(conexao, username: str, password: str):
    """Realiza login usando consulta parametrizada e verificação segura de senha."""
    cursor = conexao.cursor()
    query = "SELECT id, username, password_hash FROM usuarios WHERE username = ?"
    cursor.execute(query, (username,))
    registro = cursor.fetchone()
    if registro and verificar_senha(password, registro[2]):
        return (registro[0], registro[1])
    return None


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
