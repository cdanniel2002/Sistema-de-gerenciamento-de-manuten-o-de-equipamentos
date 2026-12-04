import sqlite3
from pathlib import Path


class BancoDados:

    def __init__(self):
        self.conexao = None
        self.caminho = Path(__file__).parent / "manutec.db"

    def conectar(self):
        self.conexao = sqlite3.connect(self.caminho)
        self.conexao.row_factory = sqlite3.Row
        self.conexao.execute("PRAGMA foreign_keys = ON")

    def criar_tabelas(self):
        self.conexao.executescript("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL,
                perfil TEXT NOT NULL CHECK (
                    perfil IN (
                        'Administrador',
                        'Solicitante',
                        'Técnico'
                    )
                )
            );

            CREATE TABLE IF NOT EXISTS equipamentos (
                codigo_patrimonio TEXT PRIMARY KEY,
                nome TEXT NOT NULL,
                localizacao TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS solicitacoes (
                codigo_solicitacao INTEGER PRIMARY KEY
                    AUTOINCREMENT,

                descricao_problema TEXT NOT NULL CHECK (
                    LENGTH(TRIM(descricao_problema)) > 0
                ),

                estado TEXT NOT NULL DEFAULT 'Pendente'
                    CHECK (
                        estado IN (
                            'Pendente',
                            'Atribuída',
                            'Em andamento',
                            'Concluída'
                        )
                    ),

                data_abertura TEXT NOT NULL
                    DEFAULT CURRENT_DATE,

                solucao_aplicada TEXT,

                codigo_patrimonio TEXT NOT NULL,
                solicitante_id INTEGER NOT NULL,
                tecnico_id INTEGER,

                FOREIGN KEY (codigo_patrimonio)
                    REFERENCES equipamentos(codigo_patrimonio),

                FOREIGN KEY (solicitante_id)
                    REFERENCES usuarios(id),

                FOREIGN KEY (tecnico_id)
                    REFERENCES usuarios(id),

                CHECK (
                    estado != 'Concluída'
                    OR (
                        solucao_aplicada IS NOT NULL
                        AND LENGTH(TRIM(solucao_aplicada)) > 0
                    )
                )
            );

            CREATE UNIQUE INDEX IF NOT EXISTS
                idx_solicitacao_ativa
            ON solicitacoes(codigo_patrimonio)
            WHERE estado IN (
                'Pendente',
                'Atribuída',
                'Em andamento'
            );
        """)

        self.conexao.commit()

    def executar(self, sql, parametros=()):
        with self.conexao:
            cursor = self.conexao.execute(sql, parametros)

        return cursor

    def consultar(self, sql, parametros=()):
        cursor = self.conexao.execute(sql, parametros)
        return cursor.fetchall()

    def desconectar(self):
        if self.conexao:
            self.conexao.close()
            self.conexao = None