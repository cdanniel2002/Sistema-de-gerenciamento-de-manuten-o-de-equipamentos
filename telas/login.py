import customtkinter as ctk

from modelos.administrador import Administrador
from modelos.solicitante import Solicitante
from modelos.tecnico import Tecnico


class TelaLogin(ctk.CTkFrame):

    def __init__(self, master, banco, ao_autenticar):
        super().__init__(master, fg_color="#F1F5F9")

        self.banco = banco
        self.ao_autenticar = ao_autenticar

        self.pack(fill="both", expand=True)

        self.criar_interface()

    def criar_interface(self):

        # Painel esquerdo
        painel_esquerdo = ctk.CTkFrame(
            self,
            width=350,
            corner_radius=0,
            fg_color="#163B65"
        )

        painel_esquerdo.pack(side="left", fill="y")
        painel_esquerdo.pack_propagate(False)

        ctk.CTkLabel(
            painel_esquerdo,
            text="MANUTEC",
            font=("Arial", 38, "bold"),
            text_color="white"
        ).pack(pady=(150, 15))

        ctk.CTkLabel(
            painel_esquerdo,
            text="Sistema de Gerenciamento\n"
                 "de Manutenção de Equipamentos",
            font=("Arial", 15),
            text_color="white",
            justify="center"
        ).pack()

        # Painel direito
        painel_direito = ctk.CTkFrame(
            self,
            fg_color="#F1F5F9",
            corner_radius=0
        )

        painel_direito.pack(
            side="right",
            fill="both",
            expand=True
        )

        formulario = ctk.CTkFrame(
            painel_direito,
            fg_color="white",
            corner_radius=15
        )

        formulario.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            formulario,
            text="Acessar sistema",
            font=("Arial", 28, "bold"),
            text_color="#163B65"
        ).pack(padx=35, pady=(30, 5))

        ctk.CTkLabel(
            formulario,
            text="Informe suas credenciais para continuar.",
            font=("Arial", 13),
            text_color="#64748B"
        ).pack(pady=(0, 25))

        # Campo de e-mail
        ctk.CTkLabel(
            formulario,
            text="E-mail",
            text_color="#163B65"
        ).pack(anchor="w", padx=35)

        self.campo_email = ctk.CTkEntry(
            formulario,
            width=320,
            height=42,
            placeholder_text="Digite seu e-mail"
        )

        self.campo_email.pack(padx=35, pady=(5, 15))

        # Campo de senha
        ctk.CTkLabel(
            formulario,
            text="Senha",
            text_color="#163B65"
        ).pack(anchor="w", padx=35)

        self.campo_senha = ctk.CTkEntry(
            formulario,
            width=320,
            height=42,
            placeholder_text="Digite sua senha",
            show="*"
        )

        self.campo_senha.pack(padx=35, pady=(5, 20))

        # Botão de login
        ctk.CTkButton(
            formulario,
            text="Entrar",
            width=320,
            height=45,
            font=("Arial", 15, "bold"),
            fg_color="#2563A6",
            hover_color="#163B65",
            command=self.entrar
        ).pack(padx=35)

        # Mensagem de erro
        self.mensagem = ctk.CTkLabel(
            formulario,
            text="",
            text_color="#DC2626",
            wraplength=320
        )

        self.mensagem.pack(pady=(10, 20))

        self.campo_email.bind(
            "<Return>", lambda evento: self.entrar()
        )

        self.campo_senha.bind(
            "<Return>", lambda evento: self.entrar()
        )

    def entrar(self):

        email = self.campo_email.get().strip()
        senha = self.campo_senha.get()

        if not email or not senha:
            self.mensagem.configure(
                text="Preencha todos os campos."
            )
            return

        resultado = self.banco.consultar("""
            SELECT * FROM usuarios
            WHERE email = ?
        """, (email,))

        if not resultado:
            self.mensagem.configure(
                text="E-mail ou senha inválidos."
            )
            return

        dados = resultado[0]

        perfis = {
            "Administrador": Administrador,
            "Solicitante": Solicitante,
            "Técnico": Tecnico
        }

        classe = perfis.get(dados["perfil"])

        if classe is None:
            self.mensagem.configure(
                text="Perfil de usuário inválido."
            )
            return

        usuario = classe(
            self.banco,
            dados["id"],
            dados["nome"],
            dados["email"],
            dados["senha"]
        )

        if usuario.autenticar(email, senha):
            self.ao_autenticar(usuario)
        else:
            self.mensagem.configure(
                text="E-mail ou senha inválidos."
            )