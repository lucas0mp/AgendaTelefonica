import datetime
from contato import Contato

class ContatoEmergencia(Contato):
    # Adiciona o slot de prioridade além dos herdados
    __slots__ = ['_prioridade']

    def __init__(self, nome: str, telefone: str, datanasc: datetime.date, e_mail: str, prioridade: bool = True):
        # Inicializa a classe base (Contato)
        super().__init__(nome, telefone, datanasc, e_mail)
        self._prioridade = prioridade

    # Property somente de leitura para prioridade
    @property
    def prioridade(self) -> bool:
        return self._prioridade

    def __str__(self) -> str:
        status_prioridade = "Alta" if self._prioridade else "Normal"
        return f"{super().__str__()}\nEmergência: Sim (Prioridade: {status_prioridade})"