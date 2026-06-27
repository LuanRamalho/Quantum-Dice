import tkinter as tk
from tkinter import messagebox
import dice

class SimuladorDadosRPG:
    def __init__(self, root):
        self.root = root
        self.root.title("RPG Dice Roller")
        self.root.geometry("480x600")
        self.root.resizable(False, False)

        # --- Paleta de Cores "Gamer/RPG" ---
        self.bg_main = "#121214"          # Fundo geral grafite escuro
        self.bg_card = "#1a1a24"          # Fundo do painel central
        self.co_purple = "#8257e5"        # Roxo vibrante (principal)
        self.co_purple_hover = "#9466ff"  # Roxo mais claro para o botão
        self.co_accent = "#00e676"        # Verde néon para destacar a soma
        self.co_text_main = "#ffffff"     # Texto branco
        self.co_text_muted = "#87868b"    # Texto cinza secundário

        self.root.configure(bg=self.bg_main)

        # --- Cabeçalho ---
        self.lbl_title = tk.Label(
            self.root, text="🎲 DICE ROLLER", 
            fg=self.co_purple, bg=self.bg_main,
            font=("Segoe UI", 26, "bold")
        )
        self.lbl_title.pack(pady=(30, 5))

        self.lbl_subtitle = tk.Label(
            self.root, text="Simulador de dados para RPG de mesa", 
            fg=self.co_text_muted, bg=self.bg_main,
            font=("Segoe UI", 10, "italic")
        )
        self.lbl_subtitle.pack(pady=(0, 20))

        # --- Painel de Entrada ---
        self.card_input = tk.Frame(self.root, bg=self.bg_card, padx=20, pady=20)
        self.card_input.pack(fill=tk.X, padx=30, pady=10)

        lbl_instruction = tk.Label(
            self.card_input, text="Digite a fórmula dos dados (Ex: 3d20, 2d6, 1d100):",
            fg=self.co_text_main, bg=self.bg_card,
            font=("Segoe UI", 11, "bold")
        )
        lbl_instruction.pack(pady=(0, 10))

        # Campo de Texto Customizado
        self.entry_dice = tk.Entry(
            self.card_input, bg=self.bg_main, fg=self.co_purple,
            insertbackground=self.co_purple, font=("Consolas", 18, "bold"),
            bd=0, highlightthickness=2, highlightbackground="#29292e",
            highlightcolor=self.co_purple, width=12, justify=tk.CENTER
        )
        self.entry_dice.pack(pady=(0, 15))
        self.entry_dice.insert(0, "3d20")  # Valor padrão original

        # Botão customizado com efeito Hover (muda de cor ao passar o mouse)
        self.btn_roll = tk.Button(
            self.card_input, text="ROLAR DADOS", 
            bg=self.co_purple, fg=self.co_text_main,
            activebackground=self.co_purple_hover, activeforeground=self.co_text_main,
            font=("Segoe UI", 12, "bold"), bd=0, cursor="hand2",
            padx=15, pady=8, command=self.rolar_dados
        )
        self.btn_roll.pack(fill=tk.X)
        
        # Bindings para efeito visual no botão
        self.btn_roll.bind("<Enter>", lambda e: self.btn_roll.config(bg=self.co_purple_hover))
        self.btn_roll.bind("<Leave>", lambda e: self.btn_roll.config(bg=self.co_purple))

        # --- Painel de Resultados (Simulando o loop de 5 jogadas) ---
        self.card_results = tk.Frame(self.root, bg=self.bg_card, padx=20, pady=20)
        self.card_results.pack(fill=tk.BOTH, expand=True, padx=30, pady=(10, 30))

        lbl_res_title = tk.Label(
            self.card_results, text="HISTÓRICO DE LANÇAMENTOS (5x)",
            fg=self.co_text_muted, bg=self.bg_card,
            font=("Segoe UI", 10, "bold")
        )
        lbl_res_title.pack(anchor=tk.W, pady=(0, 10))

        # Criando 5 labels para exibir as linhas de resultado
        self.resultado_labels = []
        for _ in range(5):
            lbl = tk.Label(
                self.card_results, text="🎲 Dados: [ - ]  |  Soma: --",
                fg=self.co_text_main, bg=self.bg_card,
                font=("Consolas", 12), anchor=tk.W
            )
            lbl.pack(fill=tk.X, pady=4)
            self.resultado_labels.append(lbl)

    def rolar_dados(self):
        formula = self.entry_dice.get().strip()

        if not formula:
            messagebox.showerror("Erro", "Por favor, digite uma fórmula de dados válida!")
            return

        try:
            # Executa o loop de 5 jogadas igual ao seu código original
            for i in range(5):
                dados = dice.roll(formula)
                
                # Garante que tratamos o retorno como uma lista (algumas fórmulas retornam int direto se for 1 dado)
                if isinstance(dados, int):
                    dados = [dados]
                    
                soma = sum(dados)
                
                # Atualiza o texto da linha correspondente na interface
                texto_formatado = f"🎲 Dados: {str(dados):<15} | Soma: {soma}"
                self.resultado_labels[i].config(text=texto_formatado, fg=self.co_text_main)
                
        except Exception:
            messagebox.showerror("Erro de Formato", "Fórmula inválida! Use o padrão internacional (ex: 3d20).")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorDadosRPG(root)
    root.mainloop()