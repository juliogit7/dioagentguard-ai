"""
Testes automatizados do laboratório de AppSec.
Verifica que a versão vulnerável sofre bypass por SQL Injection e que a versão
corrigida bloqueia a injeção e valida corretamente a senha com PBKDF2 + salt.

Como executar:
    python -m unittest lab/test_app.py -v
"""

import unittest

from lab.app import inicializar_banco as init_vuln, login_vulneravel
from lab.app_corrigido import inicializar_banco as init_seguro, login_seguro


class TestAppSecLab(unittest.TestCase):
    def test_login_vulneravel_aceita_sql_injection(self):
        """Demonstra que a concatenação direta permite bypass de autenticação."""
        conn = init_vuln()
        try:
            payload_sqli = "' OR '1'='1"
            resultado = login_vulneravel(conn, payload_sqli, payload_sqli)
            self.assertIsNotNone(resultado)
            self.assertEqual(resultado[1], "admin")
        finally:
            conn.close()

    def test_login_seguro_bloqueia_sql_injection(self):
        """Garante que a consulta parametrizada rejeita o payload de SQL Injection."""
        conn = init_seguro()
        try:
            payload_sqli = "' OR '1'='1"
            resultado = login_seguro(conn, payload_sqli, payload_sqli)
            self.assertIsNone(resultado)
        finally:
            conn.close()

    def test_login_seguro_aceita_credenciais_validas(self):
        """Garante que o usuário legítimo continua autenticando normalmente."""
        conn = init_seguro()
        try:
            resultado = login_seguro(conn, "admin", "senha_super_secreta")
            self.assertIsNotNone(resultado)
            self.assertEqual(resultado[1], "admin")
        finally:
            conn.close()

    def test_login_seguro_rejeita_senha_incorreta(self):
        """Garante que senha errada não autentica."""
        conn = init_seguro()
        try:
            resultado = login_seguro(conn, "admin", "senha_errada")
            self.assertIsNone(resultado)
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
