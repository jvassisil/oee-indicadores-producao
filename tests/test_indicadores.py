"""
Testes automazados para valiação dos cálculos dos indicadores, verificando se essas funções retornam os resultados esperados.
"""

import pytest #biblioteca de testes
from src.indicadores import disponibilidade, desempenho, qualidade, oee # chamando as funções do arquivo indicadores


def test_disponibilidade():
    assert disponibilidade(480, 60) == pytest.approx(0.875)


def test_desempenho():
    assert desempenho(0.5, 700, 420) == pytest.approx(0.8333, abs=1e-4)


def test_qualidade():
    assert qualidade(679, 700) == pytest.approx(0.97)


def test_oee():
    d = disponibilidade(480, 60)
    p = desempenho(0.5, 700, 420)
    q = qualidade(679, 700)
    assert oee(d, p, q) == pytest.approx(0.7073, abs=1e-4)