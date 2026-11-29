# Calculadora de IMC em Python

[![Open in Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.svg)](https://shell.cloud.google.com/cloudshell/editor?cloudshell_git_repo=https://github.com/gabrielptzlff/calculadora-imc.git&cloudshell_git_branch=main&cloudshell_open_in_editor=imc.py)

Programa que calcula o IMC (Índice de Massa Corpórea) e informa a classificação segundo a OMS.
Desenvolvido para a aula prática de Linguagem de Programação.

**Fórmula:** `IMC = peso (kg) / altura (m)²`

| IMC | Classificação |
|---|---|
| menor que 18,5 | Abaixo do peso |
| 18,5 a 24,9 | Peso normal |
| 25,0 a 29,9 | Sobrepeso |
| 30,0 a 34,9 | Obesidade grau I |
| 35,0 a 39,9 | Obesidade grau II |
| 40,0 ou mais | Obesidade grau III |

## Estrutura

```
calculadora-imc/
├── imc.py              # programa principal
├── tests/test_imc.py   # testes automatizados (unittest)
└── README.md
```

## Como executar

Não há dependências externas, só a biblioteca padrão do Python 3.

### No Google Cloud Shell (sem instalar nada)

Clique no botão **Open in Cloud Shell** acima. O repositório é clonado e o `imc.py` abre no editor. No terminal:

```bash
python3 imc.py
```

### No seu computador

```bash
git clone https://github.com/gabrielptzlff/calculadora-imc.git
cd calculadora-imc
```

| Sistema | Comando |
|---|---|
| Windows (PowerShell ou CMD) | `python imc.py` |
| Linux / macOS / Cloud Shell | `python3 imc.py` |

### Testes

```bash
python3 -m unittest discover -s tests -v
```

No Windows, use `python` no lugar de `python3`.

## Regras de entrada

- **Limite de caracteres:** peso até 5 (`100,5`), altura até 4 (`1,75` ou `175`) e a resposta s/n até 3. O que passa do limite não aparece na tela.
- **Faixas aceitas:** peso de 2 a 200 kg e altura de 0,50 a 2,50 m. Fora disso, o programa pergunta de novo.
- **Altura:** pode ser digitada em metros (`1,75`) ou centímetros (`175`). Valores acima de 3 são tratados como centímetros.
- **Separador decimal:** aceita vírgula ou ponto.
- **Teclas especiais:** setas e F1 a F12 são ignoradas, e `Ctrl+C` encerra o programa sem mensagem de erro.
- **Compatibilidade:** funciona no Windows (`msvcrt`) e no Linux, macOS e Cloud Shell (`termios`).

Os limites e as faixas ficam em constantes no topo do `imc.py` (`CHAR_LIMIT_*`, `PESO_MIN`, `PESO_MAX`, `ALTURA_MIN`, `ALTURA_MAX`).

## Exemplo de uso

```
Digite seu peso em kg (2 a 200), ex.: 70,5: 70
Digite sua altura em cm ou m, ex.: 175 ou 1,75: 175
----------------------------------------
Peso:          70.0 kg
Altura:        1.75 m
IMC:           22.86
Classificação: Peso normal
----------------------------------------
```