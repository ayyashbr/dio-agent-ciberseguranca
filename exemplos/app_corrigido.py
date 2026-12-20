"""Login corrigido com consulta parametrizada.

A correcao separa CODIGO de DADOS: o SQL tem marcadores (?) e os valores
digitados vao como parametros. O banco trata a entrada sempre como dado,
nunca como comando - SQL Injection deixa de funcionar.

Uso:
    python3 app_corrigido.py <usuario> <senha>
"""

import sqlite3
import sys


def criar_banco():
    """Cria um banco em memoria com usuarios de exemplo."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    conexao.executemany(
        "INSERT INTO usuarios VALUES (?, ?)",
        [
            ("admin", "senha_super_secreta"),
            ("maria", "minha_senha_123"),
        ],
    )
    return conexao


def login(conexao, usuario, senha):
    # CORRIGIDO: consulta parametrizada, entrada nunca vira comando.
    consulta = "SELECT nome FROM usuarios WHERE nome = ? AND senha = ?"
    cursor = conexao.execute(consulta, (usuario, senha))
    return cursor.fetchone()


def main():
    if len(sys.argv) != 3:
        print("Uso: python3 app_corrigido.py <usuario> <senha>")
        sys.exit(1)

    conexao = criar_banco()
    resultado = login(conexao, sys.argv[1], sys.argv[2])

    if resultado:
        print(f"[+] Login realizado. Bem-vindo(a), {resultado[0]}!")
    else:
        print("[-] Usuario ou senha invalidos.")


if __name__ == "__main__":
    main()
