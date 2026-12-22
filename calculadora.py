"""Lógica da calculadora: avalia expressões matemáticas de forma segura."""

import ast
import operator

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
UNARIOS = {ast.UAdd: operator.pos, ast.USub: operator.neg}
LIMITE_POTENCIA = 1000


def _avaliar(no):
    if isinstance(no, ast.Expression):
        return _avaliar(no.body)
    if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
        return no.value
    if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
        esquerda, direita = _avaliar(no.left), _avaliar(no.right)
        if isinstance(no.op, ast.Pow) and abs(direita) > LIMITE_POTENCIA:
            raise ValueError("Expoente muito grande")
        return OPERADORES[type(no.op)](esquerda, direita)
    if isinstance(no, ast.UnaryOp) and type(no.op) in UNARIOS:
        return UNARIOS[type(no.op)](_avaliar(no.operand))
    raise ValueError("Expressão inválida")


def calcular(expressao: str):
    """Calcula uma expressão como '2 + 3 * (4 - 1)'.

    Aceita + - * / // % ** e também ×, ÷, ^ e vírgula decimal.
    Levanta ValueError com mensagem clara se algo estiver errado.
    """
    texto = (
        expressao.strip()
        .replace("×", "*")
        .replace("÷", "/")
        .replace("^", "**")
        .replace(",", ".")
    )
    if not texto:
        raise ValueError("Digite uma expressão")
    try:
        resultado = _avaliar(ast.parse(texto, mode="eval"))
    except ZeroDivisionError:
        raise ValueError("Divisão por zero") from None
    except SyntaxError:
        raise ValueError("Expressão inválida") from None
    if isinstance(resultado, float):
        resultado = round(resultado, 10)
        if resultado.is_integer():
            resultado = int(resultado)
    return resultado


class Historico:
    """Guarda os últimos cálculos feitos (mais antigos primeiro)."""

    def __init__(self, limite: int = 50):
        self.limite = limite
        self._itens = []

    def adicionar(self, expressao: str, resultado) -> None:
        self._itens.append((expressao.strip(), resultado))
        if len(self._itens) > self.limite:
            self._itens.pop(0)

    def listar(self) -> list:
        return list(self._itens)

    def limpar(self) -> None:
        self._itens.clear()

    def __len__(self) -> int:
        return len(self._itens)


if __name__ == "__main__":
    print("Calculadora - comandos: historico, limpar, sair")
    historico = Historico()
    while True:
        entrada = input("> ")
        comando = entrada.strip().lower()
        if comando == "sair":
            break
        if comando == "historico":
            if not len(historico):
                print("Histórico vazio")
            for expressao, resultado in historico.listar():
                print(f"{expressao} = {resultado}")
            continue
        if comando == "limpar":
            historico.limpar()
            print("Histórico apagado")
            continue
        try:
            resultado = calcular(entrada)
        except ValueError as erro:
            print(f"Erro: {erro}")
        else:
            historico.adicionar(entrada, resultado)
            print(resultado)
