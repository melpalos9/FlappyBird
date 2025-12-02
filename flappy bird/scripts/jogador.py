# scripts/jogador.py
import pygame
import os

class Jogador:
    def __init__(self, tela, x, y):
        self.tela = tela
        self.posicao = [x, y]
        self.tamanho = [40, 30]  # largura, altura
        self.rect = pygame.Rect(self.posicao, self.tamanho)

        # animação / imagens
        self.listaImagens = []
        project_root = os.path.dirname(os.path.dirname(__file__))
        assets_dir = os.path.join(project_root, "assets")
        for i in range(3):
            path = os.path.join(assets_dir, f"passaro-{i}.png")
            try:
                img = pygame.image.load(path).convert_alpha()
                img = pygame.transform.scale(img, self.tamanho)
            except Exception:
                # fallback: superfície simples
                img = pygame.Surface(self.tamanho, pygame.SRCALPHA)
                pygame.draw.ellipse(img, (255, 200, 100), (0, 0, self.tamanho[0], self.tamanho[1]))
            self.listaImagens.append(img)

        self.contador = 0
        self.imagemAtual = 0

        # física
        self.velocidadeAtual = 0.0
        self.gravidade = 0.6
        self.forca_pulo = -10
        self.velocidadeMax = 12

    def desenhar(self):
        self.contador += 1
        if self.contador > 5:
            self.contador = 0
            self.imagemAtual = (self.imagemAtual + 1) % len(self.listaImagens)
        self.tela.blit(self.listaImagens[self.imagemAtual], self.posicao)

    def atualizar(self):
        # aplicar gravidade
        self.velocidadeAtual = min(self.velocidadeAtual + self.gravidade, self.velocidadeMax)
        self.posicao[1] += self.velocidadeAtual
        self.rect = pygame.Rect(self.posicao, self.tamanho)

        # limitar dentro da tela
        altura = self.tela.get_height()
        if self.posicao[1] < 0:
            self.posicao[1] = 0
            self.velocidadeAtual = 0
        if self.posicao[1] + self.tamanho[1] > altura:
            self.posicao[1] = altura - self.tamanho[1]
            self.velocidadeAtual = 0

        # controle (também permite que atual seja usado em outros lugares)
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_SPACE] or teclas[pygame.K_UP]:
            self.pular()

    def pular(self):
        # somente executa o pulo definindo velocidade
        self.velocidadeAtual = self.forca_pulo

    def getRect(self):
        return pygame.Rect(self.posicao, self.tamanho)

    def resetar(self, x, y):
        self.posicao = [x, y]
        self.velocidadeAtual = 0
        self.rect = pygame.Rect(self.posicao, self.tamanho)
        self.imagemAtual = 0
        self.contador = 0
