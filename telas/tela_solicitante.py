import customtkinter as ctk
from tkinter import ttk, messagebox


class TelaSolicitante(ctk.CTkFrame):

    def __init__(self, master, usuario, ao_sair):
        super().__init__(master, fg_color="#F1F5F9")

        self.usuario = usuario
        self.ao_sair = ao_sair
        self.equipamento_selecionado = None

        self.pack(fill="both", expand=True)

        self.criar_interface()
        self.mostrar_nova_solicitacao()

    def criar_interface(self):

        # Menu lateral

        menu = ctk.CTkFrame(
            self,
            width=210,
            corner_radius=0,
            fg_color="#163B65"
        )

        menu.pack(side="left", fill="y")
        menu.pack_propagate(False)

        ctk.CTkLabel(
            menu,
            text="MANUTEC",
            font=("Arial", 27, "bold"),
            text_color="white"
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            menu,
            text="Solicitante",
            text_color="white"
        ).pack()

        ctk.CTkLabel(
            menu,
            text=self.usuario.nome,
            text_color="#CBD5E1",
            wraplength=180
        ).pack(pady=(5, 25))

        opcoes = [
            (
                "Nova solicitação",
                self.mostrar_nova_solicitacao
            ),
            (
                "Minhas solicitações",
                self.mostrar_solicitacoes
            )
        ]

        for texto, comando in opcoes:

            ctk.CTkButton(
                menu,
                text=texto,
                height=42,
                fg_color="#2563A6",
                hover_color="#345E8C",
                command=comando
            ).pack(fill="x", padx=15, pady=6)

        ctk.CTkButton(
            menu,
            text="Sair",
            height=40,
            fg_color="#284E77",
            command=self.ao_sair
        ).pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )

        # Área principal

        self.conteudo = ctk.CTkFrame(
            self,
            fg_color="#F1F5F9",
            corner_radius=0
        )

        self.conteudo.pack(
            side="right",
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    def limpar_conteudo(self):

        for componente in self.conteudo.winfo_children():
            componente.destroy()

    def criar_titulo(self, titulo, descricao):

        ctk.CTkLabel(
            self.conteudo,
            text=titulo,
            font=("Arial", 26, "bold"),
            text_color="#163B65"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.conteudo,
            text=descricao,
            text_color="#64748B"
        ).pack(anchor="w", pady=(0, 20))

    # Abertura de solicitações

    def mostrar_nova_solicitacao(self):

        self.limpar_conteudo()

        self.equipamento_selecionado = None

        self.criar_titulo(
            "Nova solicitação",
            "Informe o equipamento e descreva o problema."
        )

        formulario = ctk.CTkFrame(
            self.conteudo,
            fg_color="white"
        )

        formulario.pack(fill="both", expand=True)

        ctk.CTkLabel(
            formulario,
            text="Código de patrimônio",
            font=("Arial", 14, "bold"),
            text_color="#163B65"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        busca = ctk.CTkFrame(
            formulario,
            fg_color="transparent"
        )

        busca.pack(fill="x", padx=20)

        self.campo_patrimonio = ctk.CTkEntry(
            busca,
            height=40,
            placeholder_text="Digite o patrimônio"
        )

        self.campo_patrimonio.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkButton(
            busca,
            text="Buscar",
            width=100,
            height=40,
            command=self.buscar_equipamento
        ).pack(side="right")

        self.campo_patrimonio.bind(
            "<Return>",
            lambda evento: self.buscar_equipamento()
        )

        self.info_equipamento = ctk.CTkLabel(
            formulario,
            text="Nenhum equipamento selecionado.",
            text_color="#64748B",
            justify="left",
            anchor="w",
            wraplength=500
        )

        self.info_equipamento.pack(
            fill="x",
            padx=20,
            pady=15
        )

        ctk.CTkLabel(
            formulario,
            text="Descrição do problema",
            font=("Arial", 14, "bold"),
            text_color="#163B65"
        ).pack(anchor="w", padx=20, pady=(5, 5))

        self.campo_problema = ctk.CTkTextbox(
            formulario,
            height=120,
            border_width=1,
            border_color="#CBD5E1",
            fg_color="#F8FAFC"
        )

        self.campo_problema.pack(
            fill="both",
            expand=True,
            padx=20
        )

        ctk.CTkButton(
            formulario,
            text="Registrar solicitação",
            height=40,
            command=self.registrar_solicitacao
        ).pack(anchor="w", padx=20, pady=20)

    def buscar_equipamento(self):

        patrimonio = self.campo_patrimonio.get().strip()

        self.equipamento_selecionado = None

        if not patrimonio:

            self.info_equipamento.configure(
                text="Informe o código de patrimônio.",
                text_color="#DC2626"
            )

            return

        equipamento = self.usuario.buscar_equipamento(
            patrimonio
        )

        if equipamento is None:

            self.info_equipamento.configure(
                text="Equipamento não encontrado.",
                text_color="#DC2626"
            )

            return

        self.equipamento_selecionado = equipamento

        self.info_equipamento.configure(
            text=(
                f'Equipamento: {equipamento["nome"]}\n'
                f'Localização: {equipamento["localizacao"]}'
            ),
            text_color="#163B65"
        )

    def registrar_solicitacao(self):

        patrimonio = self.campo_patrimonio.get().strip()

        problema = self.campo_problema.get(
            "1.0", "end"
        ).strip()

        if self.equipamento_selecionado is None:

            messagebox.showwarning(
                "Atenção",
                "Busque um equipamento antes de registrar."
            )

            return

        if patrimonio != self.equipamento_selecionado[
            "codigo_patrimonio"
        ]:

            messagebox.showwarning(
                "Atenção",
                "O patrimônio foi alterado. "
                "Realize uma nova busca."
            )

            return

        if not problema:

            messagebox.showwarning(
                "Atenção",
                "Descreva o problema identificado."
            )

            return

        try:

            codigo = self.usuario.registrar_solicitacao(
                patrimonio,
                problema
            )

            messagebox.showinfo(
                "Sucesso",
                f"Solicitação #{codigo} registrada "
                "com sucesso!\nEstado: Pendente"
            )

            self.mostrar_solicitacoes()

        except ValueError as erro:

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    # Consulta de solicitações

    def mostrar_solicitacoes(self):

        self.limpar_conteudo()

        self.criar_titulo(
            "Minhas solicitações",
            "Acompanhe suas solicitações de manutenção."
        )

        botoes = ctk.CTkFrame(
            self.conteudo,
            fg_color="transparent"
        )

        botoes.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(
            botoes,
            text="Ver detalhes",
            command=self.ver_detalhes
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Atualizar",
            command=self.mostrar_solicitacoes
        ).pack(side="left")

        quadro = ctk.CTkFrame(
            self.conteudo,
            fg_color="white"
        )

        quadro.pack(fill="both", expand=True)

        colunas = (
            "Código",
            "Patrimônio",
            "Data de abertura",
            "Estado"
        )

        self.tabela = ttk.Treeview(
            quadro,
            columns=colunas,
            show="headings",
            selectmode="browse"
        )

        for coluna in colunas:

            self.tabela.heading(
                coluna,
                text=coluna
            )

            self.tabela.column(
                coluna,
                width=140,
                anchor="center"
            )

        self.tabela.column("Código", width=70)

        barra = ttk.Scrollbar(
            quadro,
            orient="vertical",
            command=self.tabela.yview
        )

        self.tabela.configure(
            yscrollcommand=barra.set
        )

        barra.pack(side="right", fill="y")

        self.tabela.pack(fill="both", expand=True)

        self.solicitacoes = {
            solicitacao["codigo_solicitacao"]: solicitacao
            for solicitacao in
            self.usuario.consultar_solicitacoes()
        }

        for solicitacao in self.solicitacoes.values():

            self.tabela.insert(
                "",
                "end",
                values=(
                    solicitacao["codigo_solicitacao"],
                    solicitacao["codigo_patrimonio"],
                    solicitacao["data_abertura"],
                    solicitacao["estado"]
                )
            )

    def ver_detalhes(self):

        selecionado = self.tabela.selection()

        if not selecionado:

            messagebox.showwarning(
                "Atenção",
                "Selecione uma solicitação."
            )

            return

        dados = self.tabela.item(
            selecionado[0], "values"
        )

        codigo = int(dados[0])

        solicitacao = self.solicitacoes[codigo]

        janela = ctk.CTkToplevel(self)

        janela.title("Detalhes da solicitação")
        janela.geometry("500x550")
        janela.transient(self.winfo_toplevel())
        janela.grab_set()

        quadro = ctk.CTkScrollableFrame(janela)

        quadro.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        ctk.CTkLabel(
            quadro,
            text=f"Solicitação #{codigo}",
            font=("Arial", 24, "bold"),
            text_color="#163B65"
        ).pack(pady=(10, 20))

        informacoes = [
            (
                "Patrimônio",
                solicitacao["codigo_patrimonio"]
            ),
            (
                "Data de abertura",
                solicitacao["data_abertura"]
            ),
            (
                "Estado",
                solicitacao["estado"]
            ),
            (
                "Descrição do problema",
                solicitacao["descricao_problema"]
            ),
            (
                "Solução aplicada",
                solicitacao["solucao_aplicada"]
                or "Não registrada"
            )
        ]

        for titulo, valor in informacoes:

            ctk.CTkLabel(
                quadro,
                text=titulo,
                font=("Arial", 13, "bold"),
                text_color="#163B65"
            ).pack(
                anchor="w",
                padx=15,
                pady=(10, 2)
            )

            ctk.CTkLabel(
                quadro,
                text=str(valor),
                wraplength=400,
                justify="left"
            ).pack(anchor="w", padx=15)

        ctk.CTkButton(
            janela,
            text="Fechar",
            command=janela.destroy
        ).pack(pady=(0, 15))