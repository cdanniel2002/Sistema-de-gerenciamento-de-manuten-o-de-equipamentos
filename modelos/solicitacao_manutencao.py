from modelos.estado_solicitacao import EstadoSolicitacao


class SolicitacaoManutencao:

    def __init__(self, banco, codigo_solicitacao):
        self._banco = banco
        self._codigo_solicitacao = codigo_solicitacao
        self.atualizar_dados()

    def atualizar_dados(self):
        resultado = self._banco.consultar("""
            SELECT * FROM solicitacoes
            WHERE codigo_solicitacao = ?
        """, (self._codigo_solicitacao,))

        if not resultado:
            raise ValueError("Solicitação não encontrada.")

        dados = resultado[0]

        self._descricao_problema = dados["descricao_problema"]
        self._estado = EstadoSolicitacao(dados["estado"])
        self._data_abertura = dados["data_abertura"]
        self._solucao_aplicada = dados["solucao_aplicada"]
        self._codigo_patrimonio = dados["codigo_patrimonio"]
        self._solicitante_id = dados["solicitante_id"]
        self._tecnico_id = dados["tecnico_id"]

    @property
    def codigo_solicitacao(self):
        return self._codigo_solicitacao

    @property
    def estado(self):
        return self._estado

    @property
    def descricao_problema(self):
        return self._descricao_problema

    @property
    def data_abertura(self):
        return self._data_abertura

    @property
    def solucao_aplicada(self):
        return self._solucao_aplicada

    def esta_ativa(self) -> bool:
        self.atualizar_dados()

        return self._estado in (
            EstadoSolicitacao.PENDENTE,
            EstadoSolicitacao.ATRIBUIDA,
            EstadoSolicitacao.EM_ANDAMENTO
        )

    def atribuir_tecnico(self, administrador, tecnico):
        administrador.atribuir_tecnico(
            self._codigo_solicitacao,
            tecnico.id
        )

        self.atualizar_dados()

    def iniciar_manutencao(self, tecnico):
        tecnico.iniciar_manutencao(
            self._codigo_solicitacao
        )

        self.atualizar_dados()

    def registrar_solucao(self, tecnico, descricao):
        tecnico.registrar_solucao(
            self._codigo_solicitacao,
            descricao
        )

        self.atualizar_dados()

    def concluir_manutencao(self, tecnico):
        tecnico.concluir_manutencao(
            self._codigo_solicitacao
        )

        self.atualizar_dados()