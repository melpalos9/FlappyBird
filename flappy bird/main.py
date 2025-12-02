# main.py
import pygame
from scripts.cenas import Partida, Menu
import os

pygame.init()
pygame.mixer.init()  # inicializa mixer (sons) - pode falhar silenciosamente se sem som

LARGURA, ALTURA = 600, 400
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Bird - Versão Completa")
clock = pygame.time.Clock()

# cena inicial
cenaAtual = "menu"
cenas = {
    "menu": Menu(tela),
    "partida": Partida(tela)
}

def reset_partida():
    cenas["partida"] = Partida(tela)

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                # se estiver em partida e cena ativa, faz pulo direto no jogador
                if cenaAtual == "partida":
                    cenas["partida"].jogador.pular()
            if e.key == pygame.K_r:
                # reiniciar partida
                reset_partida()
                cenaAtual = "menu"

    # atualizar e desenhar cena
    proximaCena = cenas[cenaAtual].atualizar()

    # se trocar de cena
    if proximaCena != cenaAtual:
        cenaAtual = proximaCena
        if cenaAtual == "partida":
            # recria partida (reseta)
            reset_partida()

    # desenhar cena atual
    cenas[cenaAtual].desenhar()

    pygame.display.flip()
    clock.tick(60)
