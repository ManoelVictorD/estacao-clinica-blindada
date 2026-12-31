import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from estacao_clinica import CONTROLES, avaliar


class TestEstacao(unittest.TestCase):
    def test_total(self):
        dados = {n: True for n in CONTROLES}
        dados["minutos_ensaio"] = 42
        r = avaliar(dados)
        self.assertEqual(r["pontos"], 100)
        self.assertEqual(r["tempo_volta_min"], 42)

    def test_exposta(self):
        self.assertIn("exposta", avaliar({})["veredito"])

    def test_sem_ensaio_tempo_nulo(self):
        self.assertIsNone(avaliar({"rede_isolada": True})["tempo_volta_min"])

    def test_faltam_lista(self):
        self.assertIn("usb_bloqueado", avaliar({"rede_isolada": True})["faltam"])

    def test_invalido(self):
        self.assertFalse(avaliar({"minutos_ensaio": -1})["ok"])
        self.assertFalse(avaliar({"minutos_ensaio": "x"})["ok"])
