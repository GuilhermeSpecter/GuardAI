# Codido feito pela Isadora Ferrão - DIO

#codigo Vulneravel
import sqlite3

def fazer_login(usuario, senha):
  conexao = sqlite3.connect("banco_de_dados.db")
  cursor = conexao.cursor()

  query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

  cursor.execute(query)
  resultado = cursor.fetchone()
  conexao.close()

  if resultado:
    return "Acesso Permitido!"
  else:
    return "Acesso Negado."

# Codigo seguro feito pela Copilot
import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado is not None:
        return "Acesso Permitido!"
    return "Acesso Negado."

