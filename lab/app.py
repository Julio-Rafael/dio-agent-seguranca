"""Laboratório de estudo: código PROPOSITALMENTE VULNERÁVEL.
Use apenas localmente, para aprender. Nunca publique como app real."""
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")


def login(nome, senha):
    # VULNERÁVEL: o SQL é montado juntando o que a pessoa digitou
    sql = f"SELECT * FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return conn.execute(sql).fetchone() is not None


if __name__ == "__main__":
    nome = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(nome, senha) else "Acesso negado")
