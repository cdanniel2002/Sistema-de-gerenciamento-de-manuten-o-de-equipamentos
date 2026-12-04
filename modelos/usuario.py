from abc import ABC, abstractmethod
import hashlib
import hmac
import os


class Usuario(ABC):

    def __init__(self, banco, id, nome, email, senha):
        self._banco = banco
        self._id = id
        self._nome = nome
        self._email = email
        self._senha = senha

    @property
    def id(self):
        return self._id

    @property
    def nome(self):
        return self._nome

    @property
    def email(self):
        return self._email

    @staticmethod
    def gerar_hash(senha):
        salt = os.urandom(16)

        hash_senha = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode(),
            salt,
            600000
        )

        return salt.hex() + ":" + hash_senha.hex()

    def autenticar(self, email: str, senha: str) -> bool:
        if self._email != email:
            return False

        salt, hash_armazenado = self._senha.split(":")

        hash_informado = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode(),
            bytes.fromhex(salt),
            600000
        )

        return hmac.compare_digest(
            hash_informado.hex(),
            hash_armazenado
        )

    @abstractmethod
    def consultar_solicitacoes(self) -> list:
        pass

    def pode_excluir(self) -> bool:
        resultado = self._banco.consultar("""
            SELECT codigo_solicitacao
            FROM solicitacoes
            WHERE solicitante_id = ?
               OR tecnico_id = ?
        """, (self._id, self._id))

        return len(resultado) == 0