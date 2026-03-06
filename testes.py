import unittest
import sqlite3
from sistema import AlunoService

class TestCadastroAlunos(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(':memory:')
        self.service = AlunoService(self.conn)

    def test_nome_vazio(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("", 20, "teste@email.com", 8)

    def test_nome_curto(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Ab", 20, "teste@email.com", 8)

    def test_nome_valido(self):
        aluno = self.service.cadastrar_aluno("Matheus", 20, "teste@email.com", 8)
        self.assertEqual(aluno.nome, "Matheus")

    def test_idade_menor_que_16(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Matheus", 15, "teste@email.com", 8)

    def test_idade_maior_que_100(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Matheus", 101, "teste@email.com", 8)

    def test_idade_valida(self):
        aluno = self.service.cadastrar_aluno("Matheus", 16, "teste@email.com", 8)
        self.assertEqual(aluno.idade, 16)

    def test_email_sem_arroba(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Matheus", 20, "email.com", 8)

    def test_email_sem_ponto(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Matheus", 20, "email@com", 8)

    def test_email_valido(self):
        aluno = self.service.cadastrar_aluno("Matheus", 20, "matheus@email.com", 8)
        self.assertEqual(aluno.email, "matheus@email.com")

    def test_nota_menor_que_0(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Matheus", 20, "t@e.com", -1)

    def test_nota_maior_que_10(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Matheus", 20, "t@e.com", 10.1)

    def test_status_aprovado_limite(self):
        aluno = self.service.cadastrar_aluno("Matheus", 20, "a1@e.com", 7)
        self.assertEqual(aluno.status, "Aprovado")

    def test_status_aprovado_maximo(self):
        aluno = self.service.cadastrar_aluno("Matheus", 20, "a2@e.com", 10)
        self.assertEqual(aluno.status, "Aprovado")

    def test_status_reprovado_limite(self):
        aluno = self.service.cadastrar_aluno("Matheus", 20, "r1@e.com", 6.9)
        self.assertEqual(aluno.status, "Reprovado")

    def test_status_reprovado_minimo(self):
        aluno = self.service.cadastrar_aluno("Matheus", 20, "r2@e.com", 0)
        self.assertEqual(aluno.status, "Reprovado")

    def test_email_duplicado(self):
        self.service.cadastrar_aluno("Matheus", 20, "unico@email.com", 8)
        with self.assertRaises(ValueError):
            self.service.cadastrar_aluno("Selvati", 21, "unico@email.com", 9)

if __name__ == '__main__':
    unittest.main(verbosity=2)