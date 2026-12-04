from enum import Enum


class EstadoSolicitacao(Enum):
    PENDENTE = "Pendente"
    ATRIBUIDA = "Atribuída"
    EM_ANDAMENTO = "Em andamento"
    CONCLUIDA = "Concluída"