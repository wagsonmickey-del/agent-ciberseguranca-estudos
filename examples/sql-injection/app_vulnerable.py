"""
EXEMPLO INTENCIONALMENTE VULNERÁVEL — somente para estudo local.

Usa um banco SQLite em memória e uma conta fictícia.
Não use este padrão em aplicações reais.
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


def verificar_login_vulneravel(conexao, nome, senha):
    """Demonstra o risco de montar SQL juntando entradas do usuário."""
    consulta = (
        "SELECT nome FROM usuarios "
        f"WHERE nome = '{nome}' AND senha = '{senha}'"
    )
    print("\nConsulta SQL montada pela aplicação:")
    print(consulta)

    resultado = conexao.execute(consulta).fetchone()
    return resultado is not None


def main():
    conexao = criar_banco_de_teste()

    print("Demonstração local de SQL Injection")
    nome = input("Nome de usuário fictício: ")
    senha = input("Senha fictícia: ")

    if verificar_login_vulneravel(conexao, nome, senha):
        print("Resultado: login aceito na simulação.")
    else:
        print("Resultado: login recusado na simulação.")

    conexao.close()


if __name__ == "__main__":
    main()
