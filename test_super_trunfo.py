import contextlib
import io
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import super_trunfo as jogo


class TestSuperTrunfo(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        troca = mock.patch.object(jogo, "RANKING", Path(pasta.name) / "ranking.txt")
        troca.start()
        self.addCleanup(troca.stop)

    def partida(self, respostas, baralho=None):
        with contextlib.ExitStack() as pilha:
            pilha.enter_context(mock.patch("builtins.input", side_effect=respostas))
            pilha.enter_context(contextlib.redirect_stdout(io.StringIO()))
            if baralho is not None:
                pilha.enter_context(mock.patch.object(jogo, "ler_cartas", return_value=baralho))
                pilha.enter_context(mock.patch.object(jogo.random, "shuffle"))
            return jogo.jogar(2)

    def test_todos_os_temas_carregam_oito_cartas(self):
        for tema in jogo.ler_temas():
            with self.subTest(tema=tema[1]):
                self.assertEqual(len(jogo.ler_cartas(tema[2])), 8)

    def test_ranking_soma_e_ordena(self):
        for nome in ["Ana", "Beto", "Beto"]:
            jogo.salvar_vitoria(nome)
        self.assertEqual(jogo.ordenar_ranking(jogo.ler_ranking()), [["Beto", 2], ["Ana", 1]])

    def test_nome_com_ponto_e_virgula_nao_quebra_o_ranking(self):
        jogo.salvar_vitoria(jogo.limpar_nome("Ana;Bia"))
        self.assertEqual(jogo.ler_ranking(), [["Ana Bia", 1]])

    def test_maior_atributo_vence(self):
        baralho = [{"Nome": "A", "Força": 9}, {"Nome": "B", "Força": 1}]
        self.assertEqual(self.partida(["Ana", "Beto", "1", "1"], baralho), "Ana")

    def test_empate_na_ultima_carta_nao_pontua(self):
        baralho = [{"Nome": "A", "Força": 5}, {"Nome": "B", "Força": 5}]
        self.assertIsNone(self.partida(["Ana", "Beto", "1", "1"], baralho))
        self.assertEqual(jogo.ler_ranking(), [])

    def test_partidas_aleatorias_terminam(self):
        random.seed(7)
        for _ in range(50):
            def respostas():
                yield from ["Ana", "Beto", random.choice("123")]
                while True:
                    yield random.choice("123")
            self.assertIn(self.partida(respostas()), ["Ana", "Beto", None])


if __name__ == "__main__":
    unittest.main()
