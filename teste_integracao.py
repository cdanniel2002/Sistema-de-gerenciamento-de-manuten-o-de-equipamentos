from banco.banco_dados import BancoDados
from modelos.usuario import Usuario
from modelos.administrador import Administrador
from modelos.solicitante import Solicitante
from modelos.tecnico import Tecnico
from modelos.equipamento import Equipamento
from modelos.solicitacao_manutencao import SolicitacaoManutencao
from modelos.estado_solicitacao import EstadoSolicitacao


def main():

    banco = BancoDados()

    # Banco temporário para não alterar o banco principal
    banco.caminho = ":memory:"
    banco.conectar()
    banco.criar_tabelas()

    try:

        # 1. Criar administrador
        senha_hash = Usuario.gerar_hash("123456")

        cursor = banco.executar("""
            INSERT INTO usuarios (nome, email, senha, perfil)
            VALUES (?, ?, ?, ?)
        """, (
            "Administrador",
            "admin@manutec.com",
            senha_hash,
            "Administrador"
        ))

        admin = Administrador(
            banco,
            cursor.lastrowid,
            "Administrador",
            "admin@manutec.com",
            senha_hash
        )

        assert admin.autenticar(
            "admin@manutec.com", "123456"
        )

        print("Administrador autenticado com sucesso!")

        # 2. Cadastrar solicitante e técnico
        admin.cadastrar_usuario(
            "Maria Oliveira",
            "maria@manutec.com",
            "123456",
            "Solicitante"
        )

        admin.cadastrar_usuario(
            "João Silva",
            "joao@manutec.com",
            "123456",
            "Técnico"
        )

        print("Usuários cadastrados com sucesso!")

        dados_solicitante = banco.consultar("""
            SELECT * FROM usuarios WHERE email = ?
        """, ("maria@manutec.com",))[0]

        dados_tecnico = banco.consultar("""
            SELECT * FROM usuarios WHERE email = ?
        """, ("joao@manutec.com",))[0]

        solicitante = Solicitante(
            banco,
            dados_solicitante["id"],
            dados_solicitante["nome"],
            dados_solicitante["email"],
            dados_solicitante["senha"]
        )

        tecnico = Tecnico(
            banco,
            dados_tecnico["id"],
            dados_tecnico["nome"],
            dados_tecnico["email"],
            dados_tecnico["senha"]
        )

        # 3. Cadastrar equipamento
        admin.cadastrar_equipamento(
            "PAT001",
            "Computador",
            "Laboratório de Informática"
        )

        equipamento = Equipamento(
            banco,
            "PAT001",
            "Computador",
            "Laboratório de Informática"
        )

        print("Equipamento cadastrado com sucesso!")

        # 4. Buscar equipamento
        resultado = solicitante.buscar_equipamento("PAT001")

        assert resultado is not None

        print("Equipamento encontrado:", resultado["nome"])

        # 5. Registrar solicitação
        codigo = solicitante.registrar_solicitacao(
            "PAT001",
            "Computador não está ligando."
        )

        solicitacao = SolicitacaoManutencao(banco, codigo)

        assert solicitacao.estado == EstadoSolicitacao.PENDENTE

        print("Estado:", solicitacao.estado.value)

        # 6. Atribuir técnico
        solicitacao.atribuir_tecnico(admin, tecnico)

        assert solicitacao.estado == EstadoSolicitacao.ATRIBUIDA

        print("Estado:", solicitacao.estado.value)

        # 7. Iniciar manutenção
        solicitacao.iniciar_manutencao(tecnico)

        assert solicitacao.estado == EstadoSolicitacao.EM_ANDAMENTO

        print("Estado:", solicitacao.estado.value)

        # 8 e 9. Registrar solução e concluir manutenção
        tecnico.finalizar_manutencao(
            codigo,
            "Substituição da fonte de alimentação."
        )

        solicitacao.atualizar_dados()

        assert solicitacao.estado == EstadoSolicitacao.CONCLUIDA

        print("Estado:", solicitacao.estado.value)
        print("Solução:", solicitacao.solucao_aplicada)

        # 10. Verificar regras do equipamento
        assert not equipamento.possui_solicitacao_ativa()
        assert not equipamento.pode_excluir()

        print(
            "Possui solicitação ativa:",
            equipamento.possui_solicitacao_ativa()
        )

        print(
            "Pode excluir equipamento:",
            equipamento.pode_excluir()
        )

        print("\nTeste de integração realizado com sucesso!")

    finally:
        banco.desconectar()


if __name__ == "__main__":
    main()