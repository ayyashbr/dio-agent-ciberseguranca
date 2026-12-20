"""Login vulneravel a SQL Injection - SOMENTE para laboratorio.

Este e o codigo de teste do desafio: o SQL e montado juntando o que a
pessoa digitou, sem nenhum tratamento. Nunca use este padrao em um
sistema real.

Uso:
    python3 app.py <usuario> <senha>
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
    # VULNERAVEL: entrada do usuario vira parte do comando SQL.
    consulta = (
        "SELECT nome FROM usuarios "
        f"WHERE nome = '{usuario}' AND senha = '{senha}'"
    )
    print(f"[debug] SQL executado: {consulta}")
    cursor = conexao.execute(consulta)
    return cursor.fetchone()


def main():
    if len(sys.argv) != 3:
        print("Uso: python3 app.py <usuario> <senha>")
        sys.exit(1)

    conexao = criar_banco()
    resultado = login(conexao, sys.argv[1], sys.argv[2])

    if resultado:
        print(f"[+] Login realizado. Bem-vindo(a), {resultado[0]}!")
    else:
        print("[-] Usuario ou senha invalidos.")


if __name__ == "__main__":
    main()
