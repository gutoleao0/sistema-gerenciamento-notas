import unittest

from sistema_notas import (
    cadastrar_aluno,
    calcular_media,
    verificar_situacao,
    gerar_relatorio
)


class TestSistemaNotas(unittest.TestCase):

    def test_calcular_media(self):
        notas = [8, 7, 9]
        self.assertEqual(calcular_media(notas), 8)

    def test_aluno_aprovado(self):
        self.assertEqual(verificar_situacao(8), "Aprovado")

    def test_aluno_em_recuperacao(self):
        self.assertEqual(verificar_situacao(6), "Recuperação")

    def test_aluno_reprovado(self):
        self.assertEqual(verificar_situacao(4), "Reprovado")

    def test_cadastrar_aluno(self):
        alunos = {}
        cadastrar_aluno(alunos, "Augusto", [8, 7, 9])

        self.assertIn("Augusto", alunos)
        self.assertEqual(alunos["Augusto"], [8, 7, 9])

    def test_gerar_relatorio(self):
        alunos = {
            "Augusto": [8, 7, 9]
        }

        relatorio = gerar_relatorio(alunos)

        self.assertEqual(relatorio[0]["nome"], "Augusto")
        self.assertEqual(relatorio[0]["media"], 8)
        self.assertEqual(relatorio[0]["situacao"], "Aprovado")


if __name__ == "__main__":
    unittest.main()
