"""
EXEMPLO DIDÁTICO — consulta parametrizada contra SQL Injection.

Usa SQLite em memória e uma conta fictícia.
Não é um sistema de autenticação pronto para produção.
"""

import sqlite3


def criar_banco_de_teste():
    """Cria um banco temporário com uma conta fictícia."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (nome TEXT, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios VALUES (?, ?)",
        ("aluno", "senha-demo-123"),
    )
    return conexao


def verificar_login_seguro(conexao, nome, senha):
    """Consulta o banco usando parâmetros separados do comando SQL."""
    consulta = (
        "SELECT nome FROM usuarios "
        "WHERE nome = ? AND senha = ?"
    )
    resultado = conexao.execute(
        consulta,
        (nome, senha),
    ).fetchone()
    return resultado is not None


def main():
    conexao = criar_banco_de_teste()

    print("Demonstração local de consulta parametrizada")
    nome = input("Nome de usuário fictício: ")
    senha = input("Senha fictícia: ")

    if verificar_login_seguro(conexao, nome, senha):
        print("Resultado: login aceito na simulação.")
    else:
        print("Resultado: login recusado na simulação.")

    conexao.close()


if __name__ == "__main__":
    main()
