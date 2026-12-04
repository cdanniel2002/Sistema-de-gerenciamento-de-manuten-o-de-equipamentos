import customtkinter as ctk

from banco.banco_dados import BancoDados

from modelos.usuario import Usuario
from modelos.administrador import Administrador
from modelos.solicitante import Solicitante
from modelos.tecnico import Tecnico

from telas.login import TelaLogin
from telas.tela_administrador import TelaAdministrador
from telas.tela_solicitante import TelaSolicitante
from telas.tela_tecnico import TelaTecnico


def criar_administrador_inicial(banco):

    resultado = banco.consultar("""
        SELECT id FROM usuarios
        WHERE perfil = 'Administrador'
    """)

    if not resultado:

        senha_hash = Usuario.gerar_hash("123456")

        banco.executar("""
            INSERT INTO usuarios (
                nome, email, senha, perfil
            )
            VALUES (?, ?, ?, ?)
        """, (
            "Administrador",
            "admin@manutec.com",
            senha_hash,
            "Administrador"
        ))


def main():

    banco = BancoDados()
    banco.conectar()
    banco.criar_tabelas()

    criar_administrador_inicial(banco)

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()

    janela.title("Manutec")
    janela.geometry("1000x600")
    janela.minsize(850, 550)

    def limpar_janela():

        for componente in janela.winfo_children():
            componente.destroy()

    def mostrar_login():

        limpar_janela()

        TelaLogin(
            janela,
            banco,
            ao_autenticar
        )

    def ao_autenticar(usuario):

        limpar_janela()

        if isinstance(usuario, Administrador):

            TelaAdministrador(
                janela,
                usuario,
                mostrar_login
            )

        elif isinstance(usuario, Solicitante):

            TelaSolicitante(
                janela,
                usuario,
                mostrar_login
            )

        elif isinstance(usuario, Tecnico):

            TelaTecnico(
                janela,
                usuario,
                mostrar_login
            )

        else:

            mostrar_login()

    def fechar():

        banco.desconectar()
        janela.destroy()

    janela.protocol("WM_DELETE_WINDOW", fechar)

    mostrar_login()

    janela.mainloop()


if __name__ == "__main__":
    main()