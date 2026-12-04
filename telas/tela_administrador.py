import customtkinter as ctk
from tkinter import ttk, messagebox


class TelaAdministrador(ctk.CTkFrame):

    def __init__(self, master, usuario, ao_sair):
        super().__init__(master, fg_color="#F1F5F9")

        self.usuario = usuario
        self.ao_sair = ao_sair

        self.pack(fill="both", expand=True)

        self.criar_interface()
        self.mostrar_usuarios()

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
            text="Administrador",
            text_color="white"
        ).pack(pady=(0, 30))

        opcoes = [
            ("Usuários", self.mostrar_usuarios),
            ("Equipamentos", self.mostrar_equipamentos),
            ("Solicitações", self.mostrar_solicitacoes)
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
        ).pack(side="bottom", fill="x", padx=15, pady=20)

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

    def criar_tabela(self, colunas):

        quadro = ctk.CTkFrame(
            self.conteudo,
            fg_color="white"
        )

        quadro.pack(fill="both", expand=True)

        tabela = ttk.Treeview(
            quadro,
            columns=colunas,
            show="headings",
            selectmode="browse"
        )

        for coluna in colunas:
            tabela.heading(coluna, text=coluna)
            tabela.column(coluna, width=120, anchor="center")

        barra = ttk.Scrollbar(
            quadro,
            orient="vertical",
            command=tabela.yview
        )

        tabela.configure(yscrollcommand=barra.set)

        barra.pack(side="right", fill="y")
        tabela.pack(fill="both", expand=True)

        return tabela

    # Gerenciamento de usuários

    def mostrar_usuarios(self):

        self.limpar_conteudo()

        self.criar_titulo(
            "Gerenciamento de usuários",
            "Cadastre e gerencie os usuários do sistema."
        )

        botoes = ctk.CTkFrame(
            self.conteudo,
            fg_color="transparent"
        )

        botoes.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(
            botoes,
            text="+ Novo usuário",
            command=self.cadastrar_usuario
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Editar",
            command=self.editar_usuario
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Excluir",
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.excluir_usuario
        ).pack(side="left")

        self.tabela_usuarios = self.criar_tabela(
            ("ID", "Nome", "E-mail", "Perfil")
        )

        self.tabela_usuarios.column("ID", width=40)
        self.tabela_usuarios.column("Nome", width=150)
        self.tabela_usuarios.column("E-mail", width=200)

        for usuario in self.usuario.consultar_usuarios():

            self.tabela_usuarios.insert(
                "",
                "end",
                values=(
                    usuario["id"],
                    usuario["nome"],
                    usuario["email"],
                    usuario["perfil"]
                )
            )

    def obter_usuario_selecionado(self):

        selecionado = self.tabela_usuarios.selection()

        if not selecionado:
            messagebox.showwarning(
                "Atenção",
                "Selecione um usuário."
            )
            return None

        return self.tabela_usuarios.item(
            selecionado[0], "values"
        )

    def cadastrar_usuario(self):
        self.formulario_usuario()

    def editar_usuario(self):

        dados = self.obter_usuario_selecionado()

        if dados:
            self.formulario_usuario(dados)

    def formulario_usuario(self, dados=None):

        janela = ctk.CTkToplevel(self)

        janela.title(
            "Editar usuário" if dados else "Cadastrar usuário"
        )

        janela.geometry("400x440")
        janela.resizable(False, False)
        janela.transient(self.winfo_toplevel())
        janela.grab_set()

        ctk.CTkLabel(
            janela,
            text="Nome"
        ).pack(anchor="w", padx=30, pady=(20, 5))

        nome = ctk.CTkEntry(janela, width=340)
        nome.pack()

        ctk.CTkLabel(
            janela,
            text="E-mail"
        ).pack(anchor="w", padx=30, pady=(15, 5))

        email = ctk.CTkEntry(janela, width=340)
        email.pack()

        if dados:

            nome.insert(0, dados[1])
            email.insert(0, dados[2])

        else:

            ctk.CTkLabel(
                janela,
                text="Senha"
            ).pack(anchor="w", padx=30, pady=(15, 5))

            senha = ctk.CTkEntry(
                janela,
                width=340,
                show="*"
            )

            senha.pack()

            ctk.CTkLabel(
                janela,
                text="Perfil"
            ).pack(anchor="w", padx=30, pady=(15, 5))

            perfil = ctk.CTkComboBox(
                janela,
                width=340,
                values=[
                    "Administrador",
                    "Solicitante",
                    "Técnico"
                ],
                state="readonly"
            )

            perfil.pack()
            perfil.set("Solicitante")

        def salvar():

            try:

                if dados:

                    self.usuario.atualizar_usuario(
                        int(dados[0]),
                        nome.get().strip(),
                        email.get().strip()
                    )

                else:

                    self.usuario.cadastrar_usuario(
                        nome.get().strip(),
                        email.get().strip(),
                        senha.get(),
                        perfil.get()
                    )

                messagebox.showinfo(
                    "Sucesso",
                    "Usuário salvo com sucesso!",
                    parent=janela
                )

                janela.destroy()
                self.mostrar_usuarios()

            except ValueError as erro:

                messagebox.showerror(
                    "Erro",
                    str(erro),
                    parent=janela
                )

        ctk.CTkButton(
            janela,
            text="Salvar",
            width=340,
            height=40,
            command=salvar
        ).pack(pady=25)

    def excluir_usuario(self):

        dados = self.obter_usuario_selecionado()

        if not dados:
            return

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir o usuário {dados[1]}?"
        )

        if confirmar:

            try:

                self.usuario.excluir_usuario(
                    int(dados[0])
                )

                messagebox.showinfo(
                    "Sucesso",
                    "Usuário excluído com sucesso!"
                )

                self.mostrar_usuarios()

            except ValueError as erro:

                messagebox.showerror(
                    "Erro",
                    str(erro)
                )

    # Gerenciamento de equipamentos

    def mostrar_equipamentos(self):

        self.limpar_conteudo()

        self.criar_titulo(
            "Gerenciamento de equipamentos",
            "Cadastre e gerencie os equipamentos da instituição."
        )

        botoes = ctk.CTkFrame(
            self.conteudo,
            fg_color="transparent"
        )

        botoes.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(
            botoes,
            text="+ Novo equipamento",
            command=self.cadastrar_equipamento
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Editar",
            command=self.editar_equipamento
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Excluir",
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.excluir_equipamento
        ).pack(side="left")

        self.tabela_equipamentos = self.criar_tabela(
            ("Patrimônio", "Nome", "Localização")
        )

        self.tabela_equipamentos.column(
            "Patrimônio", width=120
        )

        self.tabela_equipamentos.column(
            "Nome", width=200
        )

        self.tabela_equipamentos.column(
            "Localização", width=250
        )

        for equipamento in self.usuario.consultar_equipamentos():

            self.tabela_equipamentos.insert(
                "",
                "end",
                values=(
                    equipamento["codigo_patrimonio"],
                    equipamento["nome"],
                    equipamento["localizacao"]
                )
            )

    def obter_equipamento_selecionado(self):

        selecionado = self.tabela_equipamentos.selection()

        if not selecionado:

            messagebox.showwarning(
                "Atenção",
                "Selecione um equipamento."
            )

            return None

        return self.tabela_equipamentos.item(
            selecionado[0], "values"
        )

    def cadastrar_equipamento(self):

        self.formulario_equipamento()

    def editar_equipamento(self):

        dados = self.obter_equipamento_selecionado()

        if dados:
            self.formulario_equipamento(dados)

    def formulario_equipamento(self, dados=None):

        janela = ctk.CTkToplevel(self)

        janela.title(
            "Editar equipamento"
            if dados else
            "Cadastrar equipamento"
        )

        janela.geometry("400x370")
        janela.resizable(False, False)
        janela.transient(self.winfo_toplevel())
        janela.grab_set()

        # Campo de patrimônio

        ctk.CTkLabel(
            janela,
            text="Código de patrimônio"
        ).pack(anchor="w", padx=30, pady=(20, 5))

        patrimonio = ctk.CTkEntry(
            janela,
            width=340
        )

        patrimonio.pack()

        # Campo de nome

        ctk.CTkLabel(
            janela,
            text="Nome do equipamento"
        ).pack(anchor="w", padx=30, pady=(15, 5))

        nome = ctk.CTkEntry(
            janela,
            width=340
        )

        nome.pack()

        # Campo de localização

        ctk.CTkLabel(
            janela,
            text="Localização"
        ).pack(anchor="w", padx=30, pady=(15, 5))

        localizacao = ctk.CTkEntry(
            janela,
            width=340
        )

        localizacao.pack()

        # Preencher campos durante a edição

        if dados:

            patrimonio.insert(0, dados[0])
            nome.insert(0, dados[1])
            localizacao.insert(0, dados[2])

            patrimonio.configure(state="disabled")

        def salvar():

            try:

                if dados:

                    self.usuario.atualizar_equipamento(
                        dados[0],
                        nome.get().strip(),
                        localizacao.get().strip()
                    )

                else:

                    self.usuario.cadastrar_equipamento(
                        patrimonio.get().strip(),
                        nome.get().strip(),
                        localizacao.get().strip()
                    )

                messagebox.showinfo(
                    "Sucesso",
                    "Equipamento salvo com sucesso!",
                    parent=janela
                )

                janela.destroy()

                self.mostrar_equipamentos()

            except ValueError as erro:

                messagebox.showerror(
                    "Erro",
                    str(erro),
                    parent=janela
                )

        ctk.CTkButton(
            janela,
            text="Salvar",
            width=340,
            height=40,
            command=salvar
        ).pack(pady=25)

    def excluir_equipamento(self):

        dados = self.obter_equipamento_selecionado()

        if not dados:
            return

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir o equipamento {dados[1]}?"
        )

        if confirmar:

            try:

                self.usuario.excluir_equipamento(
                    dados[0]
                )

                messagebox.showinfo(
                    "Sucesso",
                    "Equipamento excluído com sucesso!"
                )

                self.mostrar_equipamentos()

            except ValueError as erro:

                messagebox.showerror(
                    "Erro",
                    str(erro)
                )

    # Gerenciamento de solicitações

    def mostrar_solicitacoes(self):

        self.limpar_conteudo()

        self.criar_titulo(
            "Solicitações de manutenção",
            "Acompanhe as solicitações e atribua técnicos."
        )

        botoes = ctk.CTkFrame(
            self.conteudo,
            fg_color="transparent"
        )

        botoes.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(
            botoes,
            text="Ver detalhes",
            command=self.ver_detalhes_solicitacao
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Atribuir técnico",
            command=self.atribuir_tecnico
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            botoes,
            text="Atualizar",
            command=self.mostrar_solicitacoes
        ).pack(side="left")

        self.tabela_solicitacoes = self.criar_tabela(
            (
                "Código",
                "Patrimônio",
                "Solicitante",
                "Estado",
                "Técnico"
            )
        )

        self.tabela_solicitacoes.column(
            "Código", width=60
        )

        self.tabela_solicitacoes.column(
            "Patrimônio", width=100
        )

        self.tabela_solicitacoes.column(
            "Solicitante", width=140
        )

        self.tabela_solicitacoes.column(
            "Estado", width=120
        )

        self.tabela_solicitacoes.column(
            "Técnico", width=140
        )

        usuarios = {
            usuario["id"]: usuario["nome"]
            for usuario in self.usuario.consultar_usuarios()
        }

        self.solicitacoes = {
            solicitacao["codigo_solicitacao"]: solicitacao
            for solicitacao in self.usuario.consultar_solicitacoes()
        }

        for solicitacao in self.solicitacoes.values():

            nome_solicitante = usuarios.get(
                solicitacao["solicitante_id"],
                "Não encontrado"
            )

            nome_tecnico = usuarios.get(
                solicitacao["tecnico_id"],
                "Não atribuído"
            )

            self.tabela_solicitacoes.insert(
                "",
                "end",
                values=(
                    solicitacao["codigo_solicitacao"],
                    solicitacao["codigo_patrimonio"],
                    nome_solicitante,
                    solicitacao["estado"],
                    nome_tecnico
                )
            )

    def obter_solicitacao_selecionada(self):

        selecionado = self.tabela_solicitacoes.selection()

        if not selecionado:

            messagebox.showwarning(
                "Atenção",
                "Selecione uma solicitação."
            )

            return None

        return self.tabela_solicitacoes.item(
            selecionado[0], "values"
        )

    def ver_detalhes_solicitacao(self):

        dados = self.obter_solicitacao_selecionada()

        if not dados:
            return

        codigo = int(dados[0])

        solicitacao = self.solicitacoes[codigo]

        janela = ctk.CTkToplevel(self)

        janela.title("Detalhes da solicitação")
        janela.geometry("500x600")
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
            ("Patrimônio", dados[1]),
            ("Solicitante", dados[2]),
            ("Estado", dados[3]),
            ("Técnico", dados[4]),
            ("Data de abertura", solicitacao["data_abertura"]),
            ("Descrição do problema",
             solicitacao["descricao_problema"]),
            ("Solução aplicada",
             solicitacao["solucao_aplicada"] or "Não registrada")
        ]

        for titulo, valor in informacoes:

            ctk.CTkLabel(
                quadro,
                text=titulo,
                font=("Arial", 13, "bold"),
                text_color="#163B65"
            ).pack(anchor="w", padx=15, pady=(10, 2))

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

    def atribuir_tecnico(self):

        dados = self.obter_solicitacao_selecionada()

        if not dados:
            return

        if dados[3] != "Pendente":

            messagebox.showwarning(
                "Atenção",
                "Somente solicitações pendentes "
                "podem receber um técnico."
            )

            return

        tecnicos = {
            f'{usuario["id"]} - {usuario["nome"]}':
                usuario["id"]

            for usuario in self.usuario.consultar_usuarios()

            if usuario["perfil"] == "Técnico"
        }

        if not tecnicos:

            messagebox.showwarning(
                "Atenção",
                "Não existem técnicos cadastrados."
            )

            return

        janela = ctk.CTkToplevel(self)

        janela.title("Atribuir técnico")
        janela.geometry("400x280")
        janela.resizable(False, False)
        janela.transient(self.winfo_toplevel())
        janela.grab_set()

        ctk.CTkLabel(
            janela,
            text=f"Solicitação #{dados[0]}",
            font=("Arial", 22, "bold"),
            text_color="#163B65"
        ).pack(pady=(25, 15))

        ctk.CTkLabel(
            janela,
            text="Selecione o técnico responsável:"
        ).pack(pady=(5, 10))

        campo_tecnico = ctk.CTkComboBox(
            janela,
            width=340,
            values=list(tecnicos.keys()),
            state="readonly"
        )

        campo_tecnico.pack()

        campo_tecnico.set("Selecione um técnico")

        def confirmar():

            selecionado = campo_tecnico.get()

            if selecionado not in tecnicos:

                messagebox.showwarning(
                    "Atenção",
                    "Selecione um técnico.",
                    parent=janela
                )

                return

            try:

                self.usuario.atribuir_tecnico(
                    int(dados[0]),
                    tecnicos[selecionado]
                )

                messagebox.showinfo(
                    "Sucesso",
                    "Técnico atribuído com sucesso!",
                    parent=janela
                )

                janela.destroy()

                self.mostrar_solicitacoes()

            except ValueError as erro:

                messagebox.showerror(
                    "Erro",
                    str(erro),
                    parent=janela
                )

        ctk.CTkButton(
            janela,
            text="Confirmar atribuição",
            width=340,
            height=40,
            command=confirmar
        ).pack(pady=25)