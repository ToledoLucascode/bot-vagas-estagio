"""Testes das regras de filtro do bot. Rodar com: python -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bot import combina_com_as_regras


def vaga(titulo, descricao, bolsa):
    return {"titulo": titulo, "descricao": descricao, "bolsa": bolsa}


class TestFiltro(unittest.TestCase):
    def test_aceita_vaga_da_area_acima_do_piso(self):
        self.assertTrue(combina_com_as_regras(
            vaga("Estagio em Dados", "Excel e Power BI", 2200)))

    def test_recusa_bolsa_abaixo_do_piso(self):
        self.assertFalse(combina_com_as_regras(
            vaga("Estagio em Suporte de TI", "Suporte tecnico", 1500)))

    def test_recusa_fora_da_area(self):
        self.assertFalse(combina_com_as_regras(
            vaga("Estagio Administrativo", "Rotinas de escritorio", 2500)))

    def test_ti_nao_casa_dentro_de_administrativo(self):
        self.assertFalse(combina_com_as_regras(
            vaga("Auxiliar Administrativo", "Atendimento", 3000)))


if __name__ == "__main__":
    unittest.main()
