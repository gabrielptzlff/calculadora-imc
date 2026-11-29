import sys

# Limite de caracteres que o usuário pode digitar em cada campo
CHAR_LIMIT_PESO = 5
CHAR_LIMIT_ALTURA = 4
CHAR_LIMIT_RESPOSTA = 3

PESO_MIN, PESO_MAX = 2.0, 200.0
ALTURA_MIN, ALTURA_MAX = 0.50, 2.50

FAIXAS_IMC = [
    (18.5, "Abaixo do peso"),
    (25.0, "Peso normal"),
    (30.0, "Sobrepeso"),
    (35.0, "Obesidade grau I"),
    (40.0, "Obesidade grau II"),
    (float("inf"), "Obesidade grau III"),
]


def calcular_imc(peso: float, altura: float) -> float:
    if peso <= 0:
        raise ValueError("O peso deve ser maior que zero.")
    if altura <= 0:
        raise ValueError("A altura deve ser maior que zero.")
    return peso / (altura**2)


def classificar_imc(imc: float) -> str:
    for limite, classificacao in FAIXAS_IMC:
        if imc < limite:
            return classificacao
    return FAIXAS_IMC[-1][1]


def converter_altura(valor: float) -> float:
    return valor / 100 if valor > 3 else valor


def _ler_tecla_factory():
    try:
        import msvcrt  # Windows

        def ler_tecla() -> str:
            ch = msvcrt.getwch()
            if ch in ("\x00", "\xe0"):  # setas, F1..F12: descarta o 2º código
                msvcrt.getwch()
                return ""
            return ch

        return ler_tecla
    except ImportError:
        import termios  # Linux / macOS / Cloud Shell
        import tty

        def ler_tecla() -> str:
            fd = sys.stdin.fileno()
            antigo = termios.tcgetattr(fd)
            try:
                tty.setraw(fd)
                return sys.stdin.read(1)
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, antigo)

        return ler_tecla


def input_limitado(mensagem: str, limite: int) -> str:
    if not sys.stdin.isatty():
        return input(mensagem)

    ler_tecla = _ler_tecla_factory()
    print(mensagem, end="", flush=True)
    texto = ""
    while True:
        ch = ler_tecla()
        if ch in ("\r", "\n"):  # Enter
            print()
            return texto
        if ch == "\x03":  # Ctrl+C
            print()
            raise KeyboardInterrupt
        if ch in ("\x08", "\x7f"):  # Backspace
            if texto:
                texto = texto[:-1]
                print("\b \b", end="", flush=True)
        elif ch and ch.isprintable() and len(texto) < limite:
            texto += ch
            print(ch, end="", flush=True)
        # qualquer outra tecla (ou o 4º caractere) é simplesmente ignorada


def ler_numero(
    mensagem: str, minimo: float, maximo: float, limite: int, conversor=None
) -> float:
    while True:
        entrada = input_limitado(mensagem, limite).strip().replace(",", ".")
        if len(entrada) > limite:
            print(f"  -> Digite no máximo {limite} caracteres.")
            continue
        try:
            valor = float(entrada)
        except ValueError:
            print("  -> Valor inválido. Digite apenas números.")
            continue
        if conversor:
            valor = conversor(valor)
        if not (minimo <= valor <= maximo):
            print(f"  -> Digite um valor entre {minimo:g} e {maximo:g}.")
            continue
        return valor


def imprimir_tabela(classificacao_atual: str) -> None:
    print("\nTabela de referência (OMS):")
    inicio = 0.0
    for limite, nome in FAIXAS_IMC:
        if inicio == 0.0:
            faixa = f"menor que {limite:.1f}"
        elif limite == float("inf"):
            faixa = f"{inicio:.1f} ou mais"
        else:
            faixa = f"{inicio:.1f} a {limite - 0.1:.1f}"
        marcador = "  <-- você" if nome == classificacao_atual else ""
        print(f"  {faixa:<18} {nome}{marcador}")
        inicio = limite


def main() -> None:
    print("=" * 40)
    print("      CALCULADORA DE IMC - Python")
    print("=" * 40)

    while True:
        peso = ler_numero(
            f"\nDigite seu peso em kg ({PESO_MIN:g} a {PESO_MAX:g}), ex.: 70,5: ",
            PESO_MIN,
            PESO_MAX,
            CHAR_LIMIT_PESO,
        )
        altura = ler_numero(
            "Digite sua altura em cm ou m, ex.: 175 ou 1,75: ",
            ALTURA_MIN,
            ALTURA_MAX,
            CHAR_LIMIT_ALTURA,
            conversor=converter_altura,
        )

        imc = calcular_imc(peso, altura)
        classificacao = classificar_imc(imc)

        print("-" * 40)
        print(f"Peso:          {peso:.1f} kg")
        print(f"Altura:        {altura:.2f} m")
        print(f"IMC:           {imc:.2f}")
        print(f"Classificação: {classificacao}")
        print("-" * 40)
        imprimir_tabela(classificacao)

        novamente = (
            input_limitado("\nDeseja calcular novamente? (s/n): ", CHAR_LIMIT_RESPOSTA)
            .strip()
            .lower()
        )
        if novamente not in ("s", "sim"):
            print("Obrigado por usar a calculadora de IMC!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma encerrado pelo usuário.")
