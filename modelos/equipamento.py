from modelos.estado_solicitacao import EstadoSolicitacao


class Equipamento:

    def __init__(self, banco, codigo_patrimonio, nome, localizacao):
        self._banco = banco
        self._codigo_patrimonio = codigo_patrimonio
        self._nome = nome
        self._localizacao = localizacao

    @property
    def codigo_patrimonio(self):
        return self._codigo_patrimonio

    @property
    def nome(self):
        return self._nome

    @property
    def localizacao(self):
        return self._localizacao

    def possui_solicitacao_ativa(self) -> bool:

        resultado = self._banco.consultar("""
            SELECT codigo_solicitacao
            FROM solicitacoes
            WHERE codigo_patrimonio = ?
              AND estado IN (?, ?, ?)
        """, (
            self._codigo_patrimonio,
            EstadoSolicitacao.PENDENTE.value,
            EstadoSolicitacao.ATRIBUIDA.value,
            EstadoSolicitacao.EM_ANDAMENTO.value
        ))

        return len(resultado) > 0

    def pode_excluir(self) -> bool:

        resultado = self._banco.consultar("""
            SELECT codigo_solicitacao
            FROM solicitacoes
            WHERE codigo_patrimonio = ?
        """, (self._codigo_patrimonio,))

        return len(resultado) == 0