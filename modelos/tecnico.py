from modelos.usuario import Usuario
from modelos.estado_solicitacao import EstadoSolicitacao


class Tecnico(Usuario):

    def consultar_solicitacoes(self):
        return self._banco.consultar("""
            SELECT * FROM solicitacoes
            WHERE tecnico_id = ?
            ORDER BY codigo_solicitacao DESC
        """, (self.id,))

    def iniciar_manutencao(self, codigo_solicitacao):

        resultado = self._banco.executar("""
            UPDATE solicitacoes
            SET estado = ?
            WHERE codigo_solicitacao = ?
              AND tecnico_id = ?
              AND estado = ?
        """, (
            EstadoSolicitacao.EM_ANDAMENTO.value,
            codigo_solicitacao,
            self.id,
            EstadoSolicitacao.ATRIBUIDA.value
        ))

        if resultado.rowcount == 0:
            raise ValueError(
                "Solicitação não atribuída a este técnico "
                "ou estado inválido."
            )

    def registrar_solucao(self, codigo_solicitacao, solucao):

        if not solucao.strip():
            raise ValueError(
                "O preenchimento da solução é obrigatório."
            )

        resultado = self._banco.executar("""
            UPDATE solicitacoes
            SET solucao_aplicada = ?
            WHERE codigo_solicitacao = ?
              AND tecnico_id = ?
              AND estado = ?
        """, (
            solucao,
            codigo_solicitacao,
            self.id,
            EstadoSolicitacao.EM_ANDAMENTO.value
        ))

        if resultado.rowcount == 0:
            raise ValueError(
                "Não foi possível registrar a solução."
            )

    def concluir_manutencao(self, codigo_solicitacao):

        resultado = self._banco.executar("""
            UPDATE solicitacoes
            SET estado = ?
            WHERE codigo_solicitacao = ?
              AND tecnico_id = ?
              AND estado = ?
              AND solucao_aplicada IS NOT NULL
              AND LENGTH(TRIM(solucao_aplicada)) > 0
        """, (
            EstadoSolicitacao.CONCLUIDA.value,
            codigo_solicitacao,
            self.id,
            EstadoSolicitacao.EM_ANDAMENTO.value
        ))

        if resultado.rowcount == 0:
            raise ValueError(
                "Não foi possível concluir a manutenção. "
                "Verifique o estado e a solução aplicada."
            )
        
    def finalizar_manutencao(self, codigo_solicitacao, solucao):
        
        if not solucao.strip():
            raise ValueError(
                "O preenchimento da solução é obrigatório."
            )
        
        resultado = self._banco.executar("""
        UPDATE solicitacoes
        SET solucao_aplicada = ?, estado = ?
        WHERE codigo_solicitacao = ?
        AND tecnico_id = ?
        AND estado = ?
        """, (
            
            solucao,
            EstadoSolicitacao.CONCLUIDA.value,
            codigo_solicitacao,
            self.id,
            EstadoSolicitacao.EM_ANDAMENTO.value
            ))
        
        if resultado.rowcount == 0:
            raise ValueError(
                "Não foi possível finalizar a manutenção."
                )