from abstractElevador import AbstractElevador
from elevadorCheioException import ElevadorCheioException
from elevadorJahNoTerreoException import ElevadorJahNoTerreoException
from elevadorJahNoUltimoAndarException import ElevadorJahNoUltimoAndarException
from elevadorJahVazioException import ElevadorJahVazioException


class Elevador(AbstractElevador):
    def __init__(self, andar_atual: int, total_andares_predio: int,
                 capacidade: int, total_pessoas: int):
        self.__total_andares_predio = total_andares_predio
        self.__andar_atual = andar_atual
        self.__capacidade = capacidade
        self.__total_pessoas = total_pessoas

    @property
    def capacidade(self):
        return self.__capacidade

    @capacidade.setter
    def capacidade(self, value):
        self.__capacidade = value

    @property
    def totalPessoas(self):
        return self.__total_pessoas

    @totalPessoas.setter
    def totalPessoas(self, value):
        self.__total_pessoas = value

    @property
    def totalAndaresPredio(self):
        return self.__total_andares_predio

    @totalAndaresPredio.setter
    def totalAndaresPredio(self, totalAndaresPredio: int):
        self.__total_andares_predio = totalAndaresPredio

    @property
    def andarAtual(self):
        return self.__andar_atual

    @andarAtual.setter
    def andarAtual(self, value):
        self.__andar_atual = value

    def descer(self):
        if (self.andarAtual == 0):
            raise ElevadorJahNoTerreoException()
        else:
            self.andarAtual -= 1

    def subir(self):
        if (self.andarAtual == self.totalAndaresPredio - 1):
            raise ElevadorJahNoUltimoAndarException()
        else:
            self.andarAtual += 1

    def entraPessoa(self):
        if (self.totalPessoas == self.capacidade):
            raise ElevadorCheioException()
        else:
            self.totalPessoas += 1

    def saiPessoa(self):
        if (self.totalPessoas == 0):
            raise ElevadorJahVazioException()
        else:
            self.totalPessoas -= 1