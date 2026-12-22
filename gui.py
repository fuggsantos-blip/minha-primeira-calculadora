"""Interface gráfica da calculadora (tkinter)."""

import tkinter as tk

from calculadora import Historico, calcular

BG = "#1e1f26"
BOTOES = [
    ["C", "(", ")", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ",", "⌫", "="],
]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.resizable(False, False)
        self.configure(bg=BG, padx=12, pady=12)

        self.visor = tk.StringVar()
        self.mensagem = tk.StringVar()
        self.historico = Historico()
        self._exibidos = []

        esquerda = tk.Frame(self, bg=BG)
        esquerda.grid(row=0, column=0, sticky="n")
        direita = tk.Frame(self, bg=BG)
        direita.grid(row=0, column=1, sticky="ns", padx=(14, 0))

        self._montar_calculadora(esquerda)
        self._montar_historico(direita)

        self.bind("<Return>", lambda _: self.pressionar("="))
        self.bind("<KP_Enter>", lambda _: self.pressionar("="))
        self.bind("<Escape>", lambda _: self.pressionar("C"))

    def _montar_calculadora(self, pai):
        entrada = tk.Entry(
            pai, textvariable=self.visor, justify="right", font=("Helvetica", 26),
            bg="#2a2c36", fg="#f2f2f2", insertbackground="#f2f2f2",
            relief="flat", width=14,
        )
        entrada.grid(row=0, column=0, columnspan=4, sticky="ew", ipady=10)
        entrada.focus_set()

        tk.Label(
            pai, textvariable=self.mensagem, anchor="e", font=("Helvetica", 11),
            bg=BG, fg="#ff7b72",
        ).grid(row=1, column=0, columnspan=4, sticky="ew", pady=(4, 8))

        for linha, rotulos in enumerate(BOTOES, start=2):
            for coluna, rotulo in enumerate(rotulos):
                destaque = rotulo == "="
                tk.Button(
                    pai, text=rotulo, width=4, height=2, font=("Helvetica", 16),
                    bg="#4c8bf5" if destaque else "#343744",
                    fg="#ffffff", activebackground="#5d99ff" if destaque else "#434756",
                    activeforeground="#ffffff", relief="flat", bd=0,
                    command=lambda r=rotulo: self.pressionar(r),
                ).grid(row=linha, column=coluna, padx=3, pady=3)

    def _montar_historico(self, pai):
        tk.Label(
            pai, text="Histórico", anchor="w", font=("Helvetica", 14, "bold"),
            bg=BG, fg="#f2f2f2",
        ).pack(fill="x")
        tk.Label(
            pai, text="Dois cliques para reutilizar", anchor="w",
            font=("Helvetica", 9), bg=BG, fg="#9aa0b4",
        ).pack(fill="x", pady=(0, 6))

        moldura = tk.Frame(pai, bg=BG)
        moldura.pack(fill="both", expand=True)
        barra = tk.Scrollbar(moldura)
        barra.pack(side="right", fill="y")
        self.lista = tk.Listbox(
            moldura, width=24, height=14, font=("Helvetica", 12),
            bg="#2a2c36", fg="#f2f2f2", selectbackground="#4c8bf5",
            relief="flat", highlightthickness=0, yscrollcommand=barra.set,
        )
        self.lista.pack(side="left", fill="both", expand=True)
        barra.config(command=self.lista.yview)
        self.lista.bind("<Double-Button-1>", self.reutilizar)

        tk.Button(
            pai, text="Limpar histórico", font=("Helvetica", 11),
            bg="#343744", fg="#ffffff", activebackground="#434756",
            activeforeground="#ffffff", relief="flat", bd=0,
            command=self.limpar_historico,
        ).pack(fill="x", pady=(8, 0), ipady=4)

    def atualizar_historico(self):
        # Mostra o cálculo mais recente no topo
        self._exibidos = list(reversed(self.historico.listar()))
        self.lista.delete(0, tk.END)
        for expressao, resultado in self._exibidos:
            self.lista.insert(tk.END, f"{expressao} = {str(resultado).replace('.', ',')}")

    def reutilizar(self, _evento=None):
        selecao = self.lista.curselection()
        if selecao:
            self.visor.set(self._exibidos[selecao[0]][0])
            self.mensagem.set("")

    def limpar_historico(self):
        self.historico.limpar()
        self.atualizar_historico()

    def pressionar(self, tecla):
        self.mensagem.set("")
        if tecla == "C":
            self.visor.set("")
        elif tecla == "⌫":
            self.visor.set(self.visor.get()[:-1])
        elif tecla == "=":
            expressao = self.visor.get()
            try:
                resultado = calcular(expressao)
            except ValueError as erro:
                self.mensagem.set(str(erro))
                return
            self.historico.adicionar(expressao, resultado)
            self.atualizar_historico()
            self.visor.set(str(resultado).replace(".", ","))
        else:
            self.visor.set(self.visor.get() + tecla)


if __name__ == "__main__":
    App().mainloop()
