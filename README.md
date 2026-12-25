## Desafio PDV com Descontos

**Simulador de ponto de venda com regras de desconto e resumo financeiro**

`Python 3.10+` · `Sem dependências externas` · `pytest` · `GitHub Actions` · `19 testes automatizados aprovados`

[Execução](#instalação-e-execução) · [Regras de negócio](#regras-de-negócio) · [Exemplos](#exemplo-de-execução) · [Testes](#testes-automatizados)

<img src="teste_oficial_01.png" alt="Execução do PDV no terminal" width="580">

Programa de linha de comando que registra compras sucessivas, aplica descontos progressivos conforme a idade do cliente e o valor da compra, valida as entradas e apresenta o resumo financeiro do dia ao encerrar.

**Trilha de Desenvolvimento Back-end · Desafio Nível 1 · Isabel Conceição Sousa**

### Sumário

- [Descrição do problema](#descrição-do-problema)
- [Objetivo do sistema](#objetivo-do-sistema)
- [Tecnologias](#tecnologias)
- [Estrutura de pastas](#estrutura-de-pastas)
- [Instalação e execução](#instalação-e-execução)
- [Regras de negócio](#regras-de-negócio)
- [Validações](#validações)
- [Exemplo de execução](#exemplo-de-execução)
- [Casos de teste oficiais](#casos-de-teste-oficiais)
- [Decisões de projeto](#decisões-de-projeto)
- [Testes automatizados](#testes-automatizados)
- [Limitações e próximos passos](#limitações-e-próximos-passos)

### Descrição do problema

Pequenos comércios aplicam descontos de forma manual no caixa, o que gera erros de cálculo, tratamento desigual entre clientes e dificuldade para fechar o caixa no fim do dia.

### Objetivo do sistema

- registrar várias compras em sequência;
- aplicar automaticamente o desconto por idade e o desconto por valor;
- impedir valores e idades inválidos;
- apresentar ao final a quantidade de compras, o total bruto, o total de descontos e o total final.

### Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3.10 ou superior | Linguagem do programa, sem bibliotecas externas |
| pytest | Testes automatizados de ponta a ponta |
| flake8 | Verificação de erros de sintaxe e nomes indefinidos |
| GitHub Actions | Executa lint e testes a cada envio, em Python 3.10, 3.11 e 3.12 |

### Estrutura de pastas

```
Desafio-PDV-Python/
├── nivel_1/
│   ├── pdv.py                       # Programa principal
│   ├── README.md                    # Enunciado e casos oficiais
│   └── teste_*.png                  # Capturas dos testes manuais
├── tests/
│   └── test_pdv.py                  # Testes automatizados
├── .github/workflows/
│   └── python-package.yml           # Integração contínua
├── teste_oficial_*.png              # Capturas de execução
└── README.md
```

### Instalação e execução

**Pré-requisitos:** Git e Python 3.10 ou superior.

```bash
git clone https://github.com/Isabel828/Desafio-PDV-Python.git
cd Desafio-PDV-Python
python nivel_1/pdv.py
```

No Windows, use `py` no lugar de `python`, se necessário. Para cada compra, informe o valor e a idade do cliente. Digite `0` no valor para encerrar e ver o resumo.

### Regras de negócio

| Regra | Condição | Desconto |
|---|---|---|
| 1. Desconto por idade | Cliente com 65 anos ou mais | 20% sobre o valor da compra |
| 2. Desconto por valor | Valor, já com o desconto da regra 1, maior que R$ 100,00 | 10% adicional |
| 3. Aplicação sequencial | Os descontos são aplicados um após o outro, não somados | 200 → 160 → 144 |
| 4. Encerramento | Valor da compra igual a 0 | Exibe o resumo do dia |

O limite é estrito: uma compra de exatamente R$ 100,00 não recebe o desconto da regra 2.

### Validações

| Entrada | Validação | Mensagem |
|---|---|---|
| Valor da compra | Deve ser numérico; aceita vírgula ou ponto como separador decimal | `Aviso: digite um valor numerico valido.` |
| Valor da compra | Não pode ser negativo | `Aviso: o valor da compra nao pode ser negativo.` |
| Idade | Deve ser um número inteiro | `Aviso: digite uma idade inteira valida.` |
| Idade | Não pode ser negativa | `Aviso: a idade nao pode ser negativa.` |

Uma entrada inválida descarta a tentativa atual e volta a pedir o valor da compra, sem registrar nada.

### Exemplo de execução

Entradas: compra de R$ 200,00 para cliente de 65 anos, compra de R$ 50,00 para cliente de 30 anos, valor negativo e encerramento.

```
=== PDV COM DESCONTOS ===

Valor da compra (0 para encerrar): 200
Idade do cliente: 65
Valor final: R$ 144.00

Valor da compra (0 para encerrar): 50
Idade do cliente: 30
Valor final: R$ 50.00

Valor da compra (0 para encerrar): -10
Aviso: o valor da compra nao pode ser negativo.

Valor da compra (0 para encerrar): 0

=== RESUMO DO DIA ===
Quantidade de compras: 2
Total bruto: R$ 250.00
Total de descontos: R$ 56.00
Total final: R$ 194.00
```

### Casos de teste oficiais

| # | Valor (R$) | Idade | Desconto por idade | Desconto por valor | Valor final |
|---|---:|---:|---:|---:|---:|
| 1 | 50,00 | 30 | – | – | 50,00 |
| 2 | 100,00 | 30 | – | – | 100,00 |
| 3 | 80,00 | 65 | 20% | – | 64,00 |
| 4 | 100,00 | 70 | 20% | – | 80,00 |
| 5 | 125,00 | 70 | 20% | – | 100,00 |
| 6 | 200,00 | 30 | – | 10% | 180,00 |
| 7 | 101,00 | 30 | – | 10% | 90,90 |
| 8 | 200,00 | 65 | 20% | 10% | 144,00 |
| 9 | 1.000,00 | 80 | 20% | 10% | 720,00 |
| 10 | 200,00 | 64 | – | 10% | 180,00 |

Os 10 casos estão automatizados em `tests/test_pdv.py` e passam.

### Decisões de projeto

| Decisão | Motivo |
|---|---|
| Programa sem funções nem `try/except` | Requisito do desafio: usar apenas `while`, `if`, `continue`, `for` e listas |
| Validação por análise do texto digitado | Substitui o `try/except` mantendo o programa protegido contra entradas inválidas |
| Arredondamento a cada desconto | Evita diferenças de centavos entre o valor exibido e o resumo |
| Testes executando o script como o usuário | Validam o comportamento real sem alterar o código exigido pelo desafio |

### Testes automatizados

```bash
pip install pytest
python -m pytest tests
```

Resultado da última execução: **19 testes, 19 aprovados, 0 falhas**.

| Grupo | O que verifica |
|---|---|
| Casos oficiais | Os 10 cenários do enunciado |
| Regras de desconto | Sem desconto, desconto por idade, por valor, sequencial e limite exato de R$ 100,00 |
| Entradas | Vírgula como separador decimal, valores negativos, texto no valor e idade inválida |
| Resumo | Quantidade de compras, total bruto, descontos e total final |

Os testes também rodam automaticamente no GitHub Actions a cada envio.

### Limitações e próximos passos

- Os valores são exibidos com ponto decimal (`144.00`); o próximo passo é formatar no padrão brasileiro (`R$ 144,00`).
- As compras ficam apenas em memória; o histórico poderia ser salvo em CSV.
- Em um nível seguinte, isolar o cálculo em funções e transformar o PDV em uma API.

### Autora

Isabel Conceição Sousa · [LinkedIn](https://www.linkedin.com/in/isabel-sousa-49b588197) · [GitHub](https://github.com/Isabel828)
