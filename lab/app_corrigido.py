"""
app_corrigido.py - Login com consulta PARAMETRIZADA (mitiga SQL Injection)

Mesma lógica do app.py, mas a entrada do usuário é enviada ao banco como DADO,
separada do comando SQL, por meio de placeholders (?).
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
    # CORREÇÃO: o SQL é fixo; os valores vão separados, como parâmetros.
    consulta = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(consulta, (usuario, senha)).fetchone()


# Observação: em um sistema real, a senha também NÃO deveria ser guardada em texto
# puro. O correto é armazenar um hash lento com salt (bcrypt, scrypt ou Argon2) e
# comparar o hash. Isso fica fora deste laboratório, que foca no SQL Injection.

if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    print("Login OK, bem-vindo" if resultado else "Usuário ou senha inválidos")
