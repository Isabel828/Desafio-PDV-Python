"""Testes de ponta a ponta do PDV: executam o script com entradas simuladas."""
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "nivel_1" / "pdv.py"


def executar(*entradas: str) -> str:
    resultado = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input="\n".join(entradas) + "\n",
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert resultado.returncode == 0, resultado.stderr
    return resultado.stdout


def test_sem_desconto():
    saida = executar("50", "30", "0")
    assert "Valor final: R$ 50.00" in saida


def test_desconto_por_idade():
    saida = executar("100", "70", "0")
    assert "Valor final: R$ 80.00" in saida


def test_descontos_sequenciais():
    # 200 -> 160 (20% por idade) -> 144 (10% por valor acima de 100)
    saida = executar("200", "65", "0")
    assert "Valor final: R$ 144.00" in saida


def test_desconto_por_valor_sem_idade():
    saida = executar("150", "30", "0")
    assert "Valor final: R$ 135.00" in saida


def test_limite_exato_de_100_nao_recebe_desconto():
    saida = executar("100", "30", "0")
    assert "Valor final: R$ 100.00" in saida


def test_aceita_virgula_como_decimal():
    saida = executar("99,90", "20", "0")
    assert "Valor final: R$ 99.90" in saida


def test_rejeita_valor_negativo_e_texto():
    saida = executar("-10", "abc", "0")
    assert "nao pode ser negativo" in saida
    assert "digite um valor numerico valido" in saida
    assert "Quantidade de compras: 0" in saida


def test_rejeita_idade_invalida():
    saida = executar("50", "vinte", "0")
    assert "digite uma idade inteira valida" in saida
    assert "Quantidade de compras: 0" in saida


def test_resumo_do_dia():
    saida = executar("200", "65", "50", "30", "0")
    assert "Quantidade de compras: 2" in saida
    assert "Total bruto: R$ 250.00" in saida
    assert "Total de descontos: R$ 56.00" in saida
    assert "Total final: R$ 194.00" in saida


import pytest  # noqa: E402

CASOS_OFICIAIS = [
    ("50", "30", "50.00"),
    ("100", "30", "100.00"),
    ("80", "65", "64.00"),
    ("100", "70", "80.00"),
    ("125", "70", "100.00"),
    ("200", "30", "180.00"),
    ("101", "30", "90.90"),
    ("200", "65", "144.00"),
    ("1000", "80", "720.00"),
    ("200", "64", "180.00"),
]


@pytest.mark.parametrize("valor,idade,esperado", CASOS_OFICIAIS)
def test_casos_oficiais_do_desafio(valor, idade, esperado):
    assert f"Valor final: R$ {esperado}" in executar(valor, idade, "0")
