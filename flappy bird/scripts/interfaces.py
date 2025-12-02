# scripts/interfaces.py
import pygame

class Texto:
    def __init__(self, tela, texto, x, y, cor=(255,255,255), tamanho=28, bold=False):
        self.tela = tela
        self.texto = texto
        self.posicao = (x, y)
        self.cor = cor
        self.tamanho = tamanho
        self.bold = bold
        pygame.font.init()
        self.fonte = pygame.font.SysFont("arial", self.tamanho, bold=self.bold)
        self.atualizar_texto(self.texto)

    def atualizar_texto(self, novo):
        self.texto = novo
        self.imagem = self.fonte.render(self.texto, True, self.cor)

    def desenhar(self):
        self.tela.blit(self.imagem, self.posicao)

class Botao:
    def __init__(self, tela, texto, x, y, largura=160, altura=48, corFundo=(0,200,0), corTexto=(255,255,255)):
        self.tela = tela
        self.texto = texto
        self.rect = pygame.Rect(x, y, largura, altura)
        self.corFundo = corFundo
        self.corTexto = corTexto
        self.fonte = pygame.font.SysFont("arial", 28, True)
        self._cooldown = 0

    def desenhar(self):
        mouse_pos = pygame.mouse.get_pos()
        hover = self.rect.collidepoint(mouse_pos)
        cor = tuple(min(255, c+20) for c in self.corFundo) if hover else self.corFundo
        pygame.draw.rect(self.tela, cor, self.rect, border_radius=8)
        pygame.draw.rect(self.tela, (255,255,255), self.rect, 2, border_radius=8)
        txt = self.fonte.render(self.texto, True, self.corTexto)
        pos = txt.get_rect(center=self.rect.center)
        self.tela.blit(txt, pos)

    def clicado(self):
        # simples: retorna True quando mouse pressionado e sobre o botão
        if self.rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            return True
        return False
