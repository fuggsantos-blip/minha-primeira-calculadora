"""Interface gráfica da calculadora (tkinter)."""

import tkinter as tk

from calculadora import calcular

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
        self.configure(bg="#1e1f26", padx=12, pady=12)

        self.visor = tk.StringVar()
        self.mensagem = tk.StringVar()

        entrada = tk.Entry(
            self, textvariable=self.visor, justify="right", font=("Helvetica", 26),
            bg="#2a2c36", fg="#f2f2f2", insertbackground="#f2f2f2",
            relief="flat", width=14,
        )
        entrada.grid(row=0, column=0, columnspan=4, sticky="ew", ipady=10)
        entrada.focus_set()

        tk.Label(
            self, textvariable=self.mensagem, anchor="e", font=("Helvetica", 11),
            bg="#1e1f26", fg="#ff7b72",
        ).grid(row=1, column=0, columnspan=4, sticky="ew", pady=(4, 8))

        for linha, rotulos in enumerate(BOTOES, start=2):
            for coluna, rotulo in enumerate(rotulos):
                destaque = rotulo == "="
                tk.Button(
                    self, text=rotulo, width=4, height=2, font=("Helvetica", 16),
                    bg="#4c8bf5" if destaque else "#343744",
                    fg="#ffffff", activebackground="#5d99ff" if destaque else "#434756",
                    activeforeground="#ffffff", relief="flat", bd=0,
                    command=lambda r=rotulo: self.pressionar(r),
                ).grid(row=linha, column=coluna, padx=3, pady=3)

        self.bind("<Return>", lambda _: self.pressionar("="))
        self.bind("<KP_Enter>", lambda _: self.pressionar("="))
        self.bind("<Escape>", lambda _: self.pressionar("C"))

    def pressionar(self, tecla):
        self.mensagem.set("")
        if tecla == "C":
            self.visor.set("")
        elif tecla == "⌫":
            self.visor.set(self.visor.get()[:-1])
        elif tecla == "=":
            try:
                self.visor.set(str(calcular(self.visor.get())).replace(".", ","))
            except ValueError as erro:
                self.mensagem.set(str(erro))
        else:
            self.visor.set(self.visor.get() + tecla)


if __name__ == "__main__":
    App().mainloop()
