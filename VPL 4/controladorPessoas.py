from abstractControladorPessoas import AbstractControladorPessoas
from cliente import Cliente
from tecnico import Tecnico


class ControladorPessoas(AbstractControladorPessoas):
    def __init__(self):
        self.__tecnicos =[]
        self.__clientes = []

    @property
    def tecnicos(self):
        return self.__tecnicos

    @tecnicos.setter
    def tecnicos(self, tecnico):
        self.__tecnicos.append(tecnico)

    @property
    def clientes(self):
        return self.__clientes
    
    @clientes.setter
    def clientes(self, cliente):
        self.__clientes.append(cliente)

    def incluiCliente(self, codigo: int, nome: str):
        existe_cliente = False
        for cliente in self.clientes:
            if cliente.codigo == codigo:
                existe_cliente = True
                break

        if not existe_cliente:
            novo_cliente = Cliente(nome, codigo)
            self.clientes = novo_cliente
            return novo_cliente
        
    def incluiTecnico(self, codigo: int, nome: str):
        existe_tecnico = False
        for tecnico in self.tecnico:
            if tecnico.codigo == codigo:
                existe_tecnico = True
                break

        if not existe_tecnico:
            novo_tecnico = Tecnico(nome, codigo)
            self.tecnicos = novo_tecnico
            return novo_tecnico