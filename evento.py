import datetime
from contato import Contato

class Evento:
    # Atributo de classe privado para contar o total de eventos
    __total_eventos = 0

    def __init__(self, descricao: str, data_inicio: datetime.date, data_fim: datetime.date, contato_associado: Contato):
        self._descricao = descricao
        self._data_inicio = data_inicio
        self._data_fim = data_fim
        self._contato_associado = contato_associado
        
        # Incrementa o atributo de classe a cada nova instância
        Evento.__total_eventos += 1

    def get_informacoes(self) -> str:
        inicio_fmt = self._data_inicio.strftime("%d/%m/%Y")
        fim_fmt = self._data_fim.strftime("%d/%m/%Y")
        return f"Evento: {self._descricao}\nPeríodo: {inicio_fmt} até {fim_fmt}\nContato: {self._contato_associado.nome}"

    # Método estático para acessar o total de eventos criados
    @staticmethod
    def get_total_eventos() -> int:
        return Evento.__total_eventos