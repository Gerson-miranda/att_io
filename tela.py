import customtkinter as ctk

# Configuração inicial do CustomTkinter
ctk.set_appearance_mode("dark")  # "light" / "dark"
ctk.set_default_color_theme("blue")

class CadastroProdutos(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Cadastro de Produtos")
        self.geometry("500x450")

        # --------- Labels e Entrys ---------
        self.lbl_codigo = ctk.CTkLabel(self, text="Código:")
        self.lbl_codigo.pack(pady=(20, 5))
        self.entry_codigo = ctk.CTkEntry(self, width=300)
        self.entry_codigo.pack()

        self.lbl_desc = ctk.CTkLabel(self, text="Descrição:")
        self.lbl_desc.pack(pady=(10, 5))
        self.entry_desc = ctk.CTkEntry(self, width=300)
        self.entry_desc.pack()

        self.lbl_fabricante = ctk.CTkLabel(self, text="Fabricante:")
        self.lbl_fabricante.pack(pady=(10, 5))
        self.entry_fabricante = ctk.CTkEntry(self, width=300)
        self.entry_fabricante.pack()

        self.lbl_preco = ctk.CTkLabel(self, text="Preço:")
        self.lbl_preco.pack(pady=(10, 5))
        self.entry_preco = ctk.CTkEntry(self, width=300)
        self.entry_preco.pack()

        self.lbl_qtd = ctk.CTkLabel(self, text="Quantidade:")
        self.lbl_qtd.pack(pady=(10, 5))
        self.entry_qtd = ctk.CTkEntry(self, width=300)
        self.entry_qtd.pack()

        # --------- Frame para Botões ---------
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=25)

        self.btn_inserir = ctk.CTkButton(btn_frame, text="Inserir", width=90)
        self.btn_inserir.grid(row=0, column=0, padx=5)

        self.btn_buscar = ctk.CTkButton(btn_frame, text="Buscar", width=90)
        self.btn_buscar.grid(row=0, column=1, padx=5)

        self.btn_atualizar = ctk.CTkButton(btn_frame, text="Atualizar", width=90)
        self.btn_atualizar.grid(row=0, column=2, padx=5)

        self.btn_excluir = ctk.CTkButton(btn_frame, text="Excluir", width=90)
        self.btn_excluir.grid(row=1, column=0, padx=5, pady=10)

        self.btn_novo = ctk.CTkButton(btn_frame, text="Novo", width=90)
        self.btn_novo.grid(row=1, column=1, padx=5, pady=10)

if __name__ == "__main__":
    app = CadastroProdutos()
    app.mainloop()
