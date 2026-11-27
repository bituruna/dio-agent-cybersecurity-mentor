"""
testar_sqli.py - Valida, no laboratório, se o SQL Injection foi mitigado.

Roda o mesmo payload clássico contra app.py (vulnerável) e app_corrigido.py
(parametrizado) e mostra o resultado. Use só com estes arquivos de laboratório.

Como rodar (na pasta do projeto):  python lab/testar_sqli.py
"""
import app
import app_corrigido

PAYLOAD_USUARIO = "admin' --"      # comenta o resto da consulta (ignora a senha)
PAYLOAD_SENHA = "qualquer coisa"

CASOS = [
    ("login legítimo", "admin", "S3nh@Lab!", True),
    ("senha errada", "admin", "errada", False),
    ("SQL Injection (admin' --)", PAYLOAD_USUARIO, PAYLOAD_SENHA, False),
    ("SQL Injection (' OR '1'='1)", "x", "' OR '1'='1", False),
]


def avaliar(nome_modulo, modulo):
    print(f"\n=== {nome_modulo} ===")
    falhas = 0
    for descricao, usuario, senha, esperado in CASOS:
        conn = modulo.criar_banco()
        entrou = modulo.login(conn, usuario, senha) is not None
        ok = entrou == esperado
        falhas += not ok
        status = "OK   " if ok else "FALHA"
        print(f"[{status}] {descricao:32} -> login {'ACEITO' if entrou else 'negado'}")
    return falhas


if __name__ == "__main__":
    f1 = avaliar("app.py (vulnerável)", app)
    f2 = avaliar("app_corrigido.py (parametrizado)", app_corrigido)
    print("\nResumo:")
    print(f"  app.py           -> {f1} caso(s) com comportamento inseguro")
    print(f"  app_corrigido.py -> {f2} caso(s) com comportamento inseguro")
    print("  SQL Injection mitigado na versão corrigida." if f2 == 0 else "  ATENÇÃO: versão corrigida ainda falha.")
