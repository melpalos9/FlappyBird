# scripts/cano.py
import pygame
import random
import os

class Cano:
    def __init__(self, tela, distancia=140, velocidade=3):
        self.tela = tela
        self.distancia = distancia
        self.velocidade = velocidade

        project_root = os.path.dirname(os.path.dirname(__file__))
        assets_dir = os.path.join(project_root, "assets")
        caminho_imagem = os.path.join(assets_dir, "cano.png")
        try:
            self.imagem = pygame.image.load(caminho_imagem).convert_alpha()
        except Exception:
            # fallback simples: retângulo
            self.imagem = pygame.Surface((80, 320), pygame.SRCALPHA)
            pygame.draw.rect(self.imagem, (80,160,80), (0,0,80,320))

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        self.gerar_nova_posicao()
        self.contado = False

    def gerar_nova_posicao(self):
        self.x = self.tela.get_width() + random.randint(50, 300)
        meio = random.randint(120, self.tela.get_height() - 160)
        self.cano_baixo_y = meio + self.distancia // 2
        self.cano_cima_y = meio - self.distancia // 2 - self.altura
        self.contado = False

    def atualizar(self):
        self.x -= self.velocidade
        if self.x < -self.largura:
            self.gerar_nova_posicao()

    def desenhar(self):
        # desenha cano invertido (cima) e normal (baixo)
        imagem_invertida = pygame.transform.flip(self.imagem, False, True)
        self.tela.blit(imagem_invertida, (self.x, self.cano_cima_y))
        self.tela.blit(self.imagem, (self.x, self.cano_baixo_y))

    def get_rects(self):
        rect_cima = pygame.Rect(self.x, self.cano_cima_y, self.largura, self.altura)
        rect_baixo = pygame.Rect(self.x, self.cano_baixo_y, self.largura, self.altura)
        return rect_cima, rect_baixo
