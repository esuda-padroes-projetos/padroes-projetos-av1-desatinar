import sqlite3

conexao = sqlite3.connect('../database-avatares.db')
cursor = conexao.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS avatares (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               prompt TEXT NOT NULL,
               caminho_imagem TEXT NOT NULL,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')

print('Banco de dados "avatares.db" e tabela "avatares" criados com sucesso!')
conexao.commit()
conexao.close()