from modelos.usuario import Usuario
from modelos.estado_solicitacao import EstadoSolicitacao
from modelos.equipamento import Equipamento


class Administrador(Usuario):

    # Gerenciamento de usuários

    def cadastrar_usuario(self, nome, email, senha, perfil):
        if not all(campo.strip() for campo in (nome, email, senha)):
            raise ValueError("Preencha todos os campos obrigatórios.")

        if perfil not in ("Administrador", "Solicitante", "Técnico"):
            raise ValueError("Perfil inválido.")

        resultado = self._banco.consultar("""
            SELECT id FROM usuarios WHERE email = ?
        """, (email,))

        if resultado:
            raise ValueError("E-mail já cadastrado.")

        senha_hash = Usuario.gerar_hash(senha)

        self._banco.executar("""
            INSERT INTO usuarios (nome, email, senha, perfil)
            VALUES (?, ?, ?, ?)
        """, (nome, email, senha_hash, perfil))

    def consultar_usuarios(self):
        return self._banco.consultar("""
            SELECT id, nome, email, perfil
            FROM usuarios
            ORDER BY nome
        """)

    def atualizar_usuario(self, id, nome, email):
        if not nome.strip() or not email.strip():
            raise ValueError("Preencha todos os campos obrigatórios.")

        resultado = self._banco.consultar("""
            SELECT id FROM usuarios
            WHERE email = ? AND id != ?
        """, (email, id))

        if resultado:
            raise ValueError("E-mail já cadastrado.")

        self._banco.executar("""
            UPDATE usuarios
            SET nome = ?, email = ?
            WHERE id = ?
        """, (nome, email, id))

    def excluir_usuario(self, id):
        resultado = self._banco.consultar("""
            SELECT codigo_solicitacao
            FROM solicitacoes
            WHERE solicitante_id = ?
               OR tecnico_id = ?
        """, (id, id))

        if resultado:
            raise ValueError(
                "Usuário vinculado a solicitações de manutenção."
            )

        if id == self.id:
            raise ValueError(
                "Não é possível excluir o próprio usuário."
            )

        self._banco.executar("""
            DELETE FROM usuarios WHERE id = ?
        """, (id,))

    # Gerenciamento de equipamentos

    def cadastrar_equipamento(self, codigo_patrimonio,
                              nome, localizacao):

        if not all(campo.strip() for campo in
                   (codigo_patrimonio, nome, localizacao)):
            raise ValueError("Preencha todos os campos obrigatórios.")

        resultado = self._banco.consultar("""
            SELECT codigo_patrimonio
            FROM equipamentos
            WHERE codigo_patrimonio = ?
        """, (codigo_patrimonio,))

        if resultado:
            raise ValueError("Patrimônio já cadastrado.")

        self._banco.executar("""
            INSERT INTO equipamentos
            (codigo_patrimonio, nome, localizacao)
            VALUES (?, ?, ?)
        """, (codigo_patrimonio, nome, localizacao))

    def consultar_equipamentos(self):
        return self._banco.consultar("""
            SELECT * FROM equipamentos
            ORDER BY nome
        """)

    
    def atualizar_equipamento(self, codigo_patrimonio,
                              nome, localizacao):

        if not nome.strip() or not localizacao.strip():
            raise ValueError("Preencha todos os campos obrigatórios.")

        resultado = self._banco.consultar("""
            SELECT * FROM equipamentos
            WHERE codigo_patrimonio = ?
        """, (codigo_patrimonio,))

        if not resultado:
            raise ValueError("Equipamento não encontrado.")

        dados = resultado[0]

        equipamento = Equipamento(
            self._banco,
            dados["codigo_patrimonio"],
            dados["nome"],
            dados["localizacao"]
        )

        if equipamento.possui_solicitacao_ativa():
            raise ValueError(
                "Não é possível alterar um equipamento "
                "que possui solicitação de manutenção ativa."
            )

        self._banco.executar("""
            UPDATE equipamentos
            SET nome = ?, localizacao = ?
            WHERE codigo_patrimonio = ?
        """, (nome, localizacao, codigo_patrimonio))


    def excluir_equipamento(self, codigo_patrimonio):
        
        resultado = self._banco.consultar("""
            SELECT * FROM equipamentos
            WHERE codigo_patrimonio = ?
        """, (codigo_patrimonio,))

        if not resultado:
            raise ValueError("Equipamento não encontrado.")

        dados = resultado[0]

        equipamento = Equipamento(
            self._banco,
            dados["codigo_patrimonio"],
            dados["nome"],
            dados["localizacao"]
        )

        if not equipamento.pode_excluir():
            raise ValueError(
                "Equipamento vinculado a solicitações de manutenção."
            )

        self._banco.executar("""
            DELETE FROM equipamentos
            WHERE codigo_patrimonio = ?
        """, (codigo_patrimonio,))

    def consultar_solicitacoes(self):
        return self._banco.consultar("""
            SELECT * FROM solicitacoes
            ORDER BY codigo_solicitacao DESC
        """)

    def atribuir_tecnico(self, codigo_solicitacao, tecnico_id):
        tecnico = self._banco.consultar("""
            SELECT id FROM usuarios
            WHERE id = ? AND perfil = 'Técnico'
        """, (tecnico_id,))

        if not tecnico:
            raise ValueError("Técnico não encontrado.")

        resultado = self._banco.executar("""
            UPDATE solicitacoes
            SET tecnico_id = ?, estado = ?
            WHERE codigo_solicitacao = ?
              AND estado = ?
        """, (
            tecnico_id,
            EstadoSolicitacao.ATRIBUIDA.value,
            codigo_solicitacao,
            EstadoSolicitacao.PENDENTE.value
        ))

        if resultado.rowcount == 0:
            raise ValueError(
                "Solicitação inexistente ou não está pendente."
            )