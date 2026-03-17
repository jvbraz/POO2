from AbstractControladorJogo import *
import random


class ControladorJogo(AbstractControladorJogo):
    def __init__(self):
        self.__personagems = []
        self.__baralho = []

    @property
    def personagems(self) -> list:
        return self.__personagems

    @property
    def baralho(self) -> list:
        return self.__baralho

    def inclui_personagem_na_lista(self, energia: int, habilidade: int,
                                   velocidade: int, resistencia: int,
                                   tipo: Tipo) -> Personagem:
        novo_personagem = Personagem(energia, habilidade,
                                     velocidade, resistencia, tipo)
        self.__personagems.append(novo_personagem)
        return novo_personagem

    def inclui_carta_no_baralho(self, personagem: Personagem) -> Carta:
        nova_carta = Carta(personagem)
        self.__baralho.append(nova_carta)
        return nova_carta

    def jogada(self, mesa: Mesa) -> Jogador:
        carta_jogador1 = mesa.carta_jogador1
        carta_jogador2 = mesa.carta_jogador2
        valor_carta_jogador1 = (carta_jogador1.personagem.energia
                                + carta_jogador1.personagem.habilidade
                                + carta_jogador1.personagem.velocidade
                                + carta_jogador1.personagem.resistencia)
        valor_carta_jogador2 = (carta_jogador2.personagem.energia
                                + carta_jogador2.personagem.habilidade
                                + carta_jogador2.personagem.velocidade
                                + carta_jogador2.personagem.resistencia)
        if valor_carta_jogador1 > valor_carta_jogador2:
            mesa.jogador1.inclui_carta_na_mao(carta_jogador1)
            mesa.jogador1.inclui_carta_na_mao(carta_jogador2)
            return mesa.jogador1
        elif valor_carta_jogador2 > valor_carta_jogador1:
            mesa.jogador2.inclui_carta_na_mao(carta_jogador2)
            mesa.jogador2.inclui_carta_na_mao(carta_jogador1)
            return mesa.jogador2
        else:
            mesa.jogador1.inclui_carta_na_mao(carta_jogador1)
            mesa.jogador2.inclui_carta_na_mao(carta_jogador2)
            return None
