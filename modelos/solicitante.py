from modelos.usuario import Usuario
from modelos.estado_solicitacao import EstadoSolicitacao
from modelos.equipamento import Equipamento


class Solicitante(Usuario):

    def buscar_equipamento(self, codigo_patrimonio):
        resultado = self._banco.consultar("""
            SELECT * FROM equipamentos
            WHERE codigo_patrimonio = ?
        """, (codigo_patrimonio,))

        if resultado:
            return resultado[0]

        return None
    
    def registrar_solicitacao(self, codigo_patrimonio, problema):
        
        if not codigo_patrimonio.strip() or not problema.strip():
            raise ValueError(
                "Preencha todos os campos obrigatórios."
            )

        dados = self.buscar_equipamento(codigo_patrimonio)

        if dados is None:
            raise ValueError("Equipamento não encontrado.")

        equipamento = Equipamento(
            self._banco,
            dados["codigo_patrimonio"],
            dados["nome"],
            dados["localizacao"]
        )

        if equipamento.possui_solicitacao_ativa():
            raise ValueError(
                "O equipamento já possui uma solicitação ativa."
            )

        cursor = self._banco.executar("""
            INSERT INTO solicitacoes (
                codigo_patrimonio,
                descricao_problema,
                estado,
                solicitante_id
            )
            VALUES (?, ?, ?, ?)
        """, (
            codigo_patrimonio,
            problema,
            EstadoSolicitacao.PENDENTE.value,
            self.id
        ))

        return cursor.lastrowid

    def consultar_solicitacoes(self):
        return self._banco.consultar("""
            SELECT * FROM solicitacoes
            WHERE solicitante_id = ?
            ORDER BY codigo_solicitacao DESC
        """, (self.id,))