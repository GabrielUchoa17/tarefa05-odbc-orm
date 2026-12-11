"""Configuração de conexão compartilhada pelas Partes A e B.

As credenciais vêm de variáveis de ambiente (ou do arquivo .env),
nunca fixas no código-fonte.
"""
import os

from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "biblioteca")
DB_USER = os.getenv("DB_USER", "biblioteca_app")  # usuário da aplicação, não root
DB_PASSWORD = os.getenv("DB_PASSWORD", "app_senha")

# Parâmetros para o driver DB-API (Parte A)
DB_CONFIG = {
    "host": DB_HOST,
    "port": DB_PORT,
    "database": DB_NAME,
    "user": DB_USER,
    "password": DB_PASSWORD,
    "charset": "utf8mb4",
    "collation": "utf8mb4_unicode_ci",
}
