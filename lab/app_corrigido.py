"""Versão corrigida do laboratório: consulta parametrizada."""
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")


def login(nome, senha):
    # Os valores vão separados do comando SQL: o banco os trata só como dado
    sql = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    return conn.execute(sql, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    nome = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(nome, senha) else "Acesso negado")
