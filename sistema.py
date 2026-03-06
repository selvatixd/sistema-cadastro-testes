import sqlite3

class Aluno:
    def __init__(self, nome, idade, email, nota, status=None):
        self.nome = nome
        self.idade = idade
        self.email = email
        self.nota = nota
        self.status = status

class AlunoService:
    def __init__(self, db_conn=None):
        self.conn = db_conn if db_conn else sqlite3.connect('alunos.db')
        self._criar_tabela()

    def _criar_tabela(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alunos (
                email TEXT PRIMARY KEY,
                nome TEXT, idade INTEGER, nota REAL, status TEXT
            )
        ''')
        self.conn.commit()

    def cadastrar_aluno(self, nome, idade, email, nota):
        if not nome or len(nome.strip()) < 3:
            raise ValueError("Nome deve ter pelo menos 3 caracteres")

        if not (16 <= idade <= 100):
            raise ValueError("Idade deve estar entre 16 e 100")

        if "@" not in email or "." not in email:
            raise ValueError("Email inválido")

        if not (0 <= nota <= 10):
            raise ValueError("Nota deve estar entre 0 e 10")

        status = "Aprovado" if nota >= 7 else "Reprovado"

        cursor = self.conn.cursor()
        cursor.execute("SELECT email FROM alunos WHERE email = ?", (email,))
        if cursor.fetchone():
            raise ValueError("Email já cadastrado")

        cursor.execute("INSERT INTO alunos VALUES (?, ?, ?, ?, ?)", 
                       (email, nome, idade, nota, status))
        self.conn.commit()

        return Aluno(nome, idade, email, nota, status)