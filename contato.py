import datetime

class Contato:
    # Define os atributos privados usando slots
    __slots__ = ['_nome', '_telefone', '_datanasc', '_e_mail']

    def __init__(self, nome: str, telefone: str, datanasc: datetime.date, e_mail: str):
        self._nome = nome
        self._telefone = telefone
        self._datanasc = datanasc
        self._e_mail = e_mail

    # Properties para Nome
    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        self._nome = valor

    # Properties para Telefone
    @property
    def telefone(self) -> str:
        return self._telefone

    @telefone.setter
    def telefone(self, valor: str):
        self._telefone = valor

    # Properties para Data de Nascimento
    @property
    def datanasc(self) -> datetime.date:
        return self._datanasc

    @datanasc.setter
    def datanasc(self, valor: datetime.date):
        self._datanasc = valor

    # Properties para E-mail
    @property
    def e_mail(self) -> str:
        return self._e_mail

    @e_mail.setter
    def e_mail(self, valor: str):
        self._e_mail = valor

    def __str__(self) -> str:
        # Formata a data como dd/mm/aaaa
        data_formatada = self._datanasc.strftime("%d/%m/%Y")
        return f"Nome: {self._nome}\nTelefone: {self._telefone}\nData de Nasc.: {data_formatada}\nE-mail: {self._e_mail}"