from typing import List, Union
from contato import Contato
from evento import Evento

class Agenda:
    # Atributos de classe privados (listas)
    __contatos: List[Contato] = []
    __eventos: List[Evento] = []

    def __init__(self, item: Union[Contato, Evento, None] = None):
        if item:
            self.adicionar(item)

    @classmethod
    def adicionar(cls, item: Union[Contato, Evento]):
        if isinstance(item, Contato):
            cls.__contatos.append(item)
        elif isinstance(item, Evento):
            cls.__eventos.append(item)

    # Métodos estáticos requisitados
    @staticmethod
    def contatos() -> List[Contato]:
        return Agenda.__contatos

    @staticmethod
    def eventos() -> List[Evento]:
        return Agenda.__eventos