"""
app.py - Login VULNERÁVEL a SQL Injection (USO EXCLUSIVO EM LABORATÓRIO)

Este arquivo existe para ser analisado pelo DIO Agent. Ele monta a consulta SQL
juntando (concatenando) o texto digitado pela pessoa, o que permite SQL Injection.
NÃO use este código em produção. A versão corrigida está em app_corrigido.py.
"""
import sqlite3


def criar_banco():
    """Cria um banco em memória com um usuário de teste (dados fictícios)."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'S3nh@Lab!')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # FALHA: a entrada do usuário vira parte do próprio comando SQL.
    consulta = (
        "SELECT id, usuario FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    print("[debug] SQL executado:", consulta)
    return conn.execute(consulta).fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    print("Login OK, bem-vindo" if resultado else "Usuário ou senha inválidos")
