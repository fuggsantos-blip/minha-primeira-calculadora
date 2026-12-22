# Calculadora em Python

Calculadora com interface gráfica (tkinter) e modo terminal. Avalia expressões
de forma segura, sem usar `eval`.

## Como usar

Requer Python 3.8+ (tkinter já vem instalado na maioria das distribuições).

```bash
git clone https://github.com/fuggsantos-blip/minha-primeira-calculadora.git
cd minha-primeira-calculadora

python gui.py            # interface gráfica
python calculadora.py    # modo terminal
```

No Linux, se faltar o tkinter: `sudo apt install python3-tk`.

## Recursos

- Soma, subtração, multiplicação, divisão, potência (`^`), módulo (`%`) e divisão inteira (`//`)
- Parênteses e precedência de operadores
- Vírgula ou ponto como separador decimal
- Histórico dos cálculos da sessão (até 50): na janela, dê dois cliques em um item para reutilizar a expressão; no terminal, digite `historico` (e `limpar` para apagar)
- Atalhos: `Enter` calcula, `Esc` limpa
- Mensagens de erro claras (divisão por zero, expressão inválida)

## Testes

```bash
python -m unittest -v
```

## Estrutura

| Arquivo | Função |
| --- | --- |
| `calculadora.py` | Lógica de cálculo, histórico e modo terminal |
| `gui.py` | Interface gráfica |
| `test_calculadora.py` | Testes automatizados |

## Ideias para evoluir

- Funções científicas (raiz, seno, log)
- Tema claro/escuro
