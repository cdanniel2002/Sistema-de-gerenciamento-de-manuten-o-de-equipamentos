import customtkinter as ctk
from tkinter import ttk, messagebox

from modelos.estado_solicitacao import EstadoSolicitacao


class TelaTecnico(ctk.CTkFrame):

    def __init__(self, master, usuario, ao_sair):
        super().__init__(master, fg_color="#F1F5F9")

        self.usuario = usuario
        self.ao_sair = ao_sair

        self.pack(fill="both", expand=True)

        self.criar_interface()
        self.mostrar_solicitacoes()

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
            text="Técnico",
            text_color="white"
        ).pack()

        ctk.CTkLabel(
            menu,
            text=self.usuario.nome,
            text_color="#CBD5E1",
            wraplength=180
        ).pack(pady=(5, 25))

        ctk.CTkButton(
            menu,
            text="Minhas manutenções",
            height=42,
            fg_color="#2563A6",
            hover_color="#345E8C",
            command=self.mostrar_solicitacoes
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

    # Consulta de manutenções

    def mostrar_solicitacoes(self):

        self.limpar_conteudo()

        self.criar_titulo(
            "Minhas manutenções",
            "Acompanhe as manutenções atribuídas a você."
        )

        botoes = ctk.CTkFrame(
            self.conteudo,
            fg_color="transparent"
        )

        botoes.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(
            botoes,
            text="Ver detalhes",
            width=110,
            command=self.ver_detalhes
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            botoes,
            text="Iniciar manutenção",
            width=140,
            command=self.iniciar_manutencao
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            botoes,
            text="Concluir manutenção",
            width=150,
            command=self.concluir_manutencao
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            botoes,
            text="Atualizar",
            width=90,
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

    def obter_solicitacao_selecionada(self):

        selecionado = self.tabela.selection()

        if not selecionado:

            messagebox.showwarning(
                "Atenção",
                "Selecione uma solicitação."
            )

            return None

        dados = self.tabela.item(
            selecionado[0], "values"
        )

        codigo = int(dados[0])

        return self.solicitacoes[codigo]

    # Visualização dos detalhes

    def ver_detalhes(self):

        solicitacao = self.obter_solicitacao_selecionada()

        if solicitacao is None:
            return

        codigo = solicitacao["codigo_solicitacao"]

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

    # Início da manutenção

    def iniciar_manutencao(self):

        solicitacao = self.obter_solicitacao_selecionada()

        if solicitacao is None:
            return

        if solicitacao["estado"] != (
            EstadoSolicitacao.ATRIBUIDA.value
        ):

            messagebox.showwarning(
                "Atenção",
                "Somente solicitações atribuídas "
                "podem ser iniciadas."
            )

            return

        codigo = solicitacao["codigo_solicitacao"]

        confirmar = messagebox.askyesno(
            "Iniciar manutenção",
            f"Deseja iniciar a manutenção "
            f"da solicitação #{codigo}?"
        )

        if not confirmar:
            return

        try:

            self.usuario.iniciar_manutencao(codigo)

            messagebox.showinfo(
                "Sucesso",
                "Manutenção iniciada com sucesso!\n"
                "Estado: Em andamento"
            )

            self.mostrar_solicitacoes()

        except ValueError as erro:

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    # Registro da solução e conclusão

    def concluir_manutencao(self):

        solicitacao = self.obter_solicitacao_selecionada()

        if solicitacao is None:
            return

        if solicitacao["estado"] != (
            EstadoSolicitacao.EM_ANDAMENTO.value
        ):

            messagebox.showwarning(
                "Atenção",
                "Somente manutenções em andamento "
                "podem ser concluídas."
            )

            return

        codigo = solicitacao["codigo_solicitacao"]

        janela = ctk.CTkToplevel(self)

        janela.title("Concluir manutenção")
        janela.geometry("500x530")
        janela.transient(self.winfo_toplevel())
        janela.grab_set()

        ctk.CTkLabel(
            janela,
            text=f"Solicitação #{codigo}",
            font=("Arial", 24, "bold"),
            text_color="#163B65"
        ).pack(pady=(20, 10))

        ctk.CTkLabel(
            janela,
            text="Descrição do problema",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=25)

        problema = ctk.CTkTextbox(
            janela,
            height=80,
            wrap="word"
        )

        problema.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        problema.insert(
            "1.0",
            solicitacao["descricao_problema"]
        )

        problema.configure(state="disabled")

        ctk.CTkLabel(
            janela,
            text="Solução aplicada",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=25)

        campo_solucao = ctk.CTkTextbox(
            janela,
            height=130,
            border_width=1,
            border_color="#CBD5E1"
        )

        campo_solucao.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(5, 10)
        )

        ctk.CTkLabel(
            janela,
            text="Registre a solução somente após "
                 "resolver o problema.",
            text_color="#64748B",
            wraplength=440
        ).pack(pady=5)

        def confirmar():

            solucao = campo_solucao.get(
                "1.0", "end"
            ).strip()

            if not solucao:

                messagebox.showwarning(
                    "Atenção",
                    "Descreva a solução aplicada.",
                    parent=janela
                )

                return

            resposta = messagebox.askyesno(
                "Confirmar conclusão",
                "O problema foi resolvido?\n\n"
                "Ao confirmar, a solução será registrada "
                "e a manutenção será concluída.",
                parent=janela
            )

            if not resposta:
                return

            try:

                self.usuario.finalizar_manutencao(
                    codigo,
                    solucao
                )

                messagebox.showinfo(
                    "Sucesso",
                    "Manutenção concluída com sucesso!",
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
            text="Registrar solução e concluir",
            height=42,
            command=confirmar
        ).pack(fill="x", padx=25, pady=20)