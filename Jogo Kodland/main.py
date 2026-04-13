import pygame
from pygame.locals import *
from sys import exit
from random import randint


pygame.init()

musica_de_fundo = pygame.mixer.music.load('Music/Scanglobe - Aqueduct.mp3')
pygame.mixer.music.play(-1)

barulho_colisao = pygame.mixer.Sound('sounds/smw_coin.wav')
barulho_morreu = pygame.mixer.Sound('sounds/smw_blargg.wav')

LARG = 640
ALTU = 480
x_cobra = int(LARG/2)
y_cobra = int(ALTU/2)

velocidade = 10
x_controle = velocidade
y_controle = 0

x_maca = randint(40,600)
y_maca = randint(50,430)

pontos = 0
fonte = pygame.font.SysFont('arial', 30, True, True)


screen = pygame.display.set_mode ((LARG, ALTU))
pygame.display.set_caption('Game')
clock1 = pygame.time.Clock()
lista_cobra = []
comprimento_inicial = 5
morreu = False

def aumenta_cobra(lista_cobra):
    for XeY in lista_cobra:
        pygame.draw.rect(screen,(0,255,0), (XeY[0], XeY[1], 20, 20))

def   reiniciar_jogo():
      global pontos,lista_cabeca, lista_cabeca, comprimento_inicial, lista_cobra, morreu, x_cobra, y_cobra, y_maca,x_maca
      pontos = 0
      lista_cobra = []
      lista_cabeca = []
      comprimento_inicial = 5
      morreu = False
      x_cobra = int(LARG/2)
      y_cobra = int(ALTU/2)
      x_maca = randint(40,600)
      y_maca = randint(50,430)

while True:
    clock1.tick(30)
    screen.fill((255,255,255))

    mensagem = f'Pontos: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (0,0,0))
    for event in pygame.event.get():
        if event.type == QUIT:  
          pygame.quit()
          exit()

        if event.type == KEYDOWN:   
          if event.key == K_a:
              if x_controle == velocidade:
                  pass
              else:
                  x_controle = -velocidade
                  y_controle = 0
          if event.key == K_d:
              if x_controle == -velocidade:
                  pass
              else:
                  x_controle = velocidade
                  y_controle = 0
          if event.key == K_w:
              if y_controle == velocidade:
                  pass
              else:
                  x_controle = 0
                  y_controle = -velocidade
          if event.key == K_s:
              if y_controle == -velocidade:
                  pass
              else:
                  x_controle = 0
                  y_controle = velocidade

    x_cobra = x_cobra + x_controle
    y_cobra = y_cobra + y_controle

    cobra = pygame.draw.rect(screen,(0,255,0),(x_cobra,y_cobra,20,20))
    maca = pygame.draw.rect(screen,(255,0,0),(x_maca,y_maca,20,20))

    if cobra.colliderect(maca):
        x_maca = randint(40, 600)
        y_maca = randint(50, 430)
        pontos += 1
        barulho_colisao.play()
        comprimento_inicial = comprimento_inicial + 1

    lista_cabeca = []
    lista_cabeca.append(x_cobra)
    lista_cabeca.append(y_cobra)

    lista_cobra.append(lista_cabeca)

    if lista_cobra.count(lista_cabeca) > 1:
        barulho_morreu.play()
        fonte2 = pygame.font.SysFont('arial', 30, True, True)
        mensagem = 'Game Over! Aperte R para jogar de novo'
        texto_formatado = fonte2.render(mensagem, True, (0,0,0))
        ret_texto = texto_formatado.get_rect()


        morreu = True
        while morreu:
            screen.fill((255,255,255))
            
            for event in pygame.event.get():
                if event.type == QUIT:  
                  pygame.quit()
                  exit()
                if event.type == KEYDOWN:   
                    if event.key == K_r:
                        reiniciar_jogo()

            ret_texto.center = (LARG//2, ALTU//2)
            screen.blit(texto_formatado, ret_texto)

            pygame.display.update()
    if x_cobra > LARG:
        x_cobra = 0
    if x_cobra < 0:
        x_cobra = LARG 
    if y_cobra > ALTU:
        y_cobra = 0
    if y_cobra < 0:
        y_cobra = ALTU 

    if len(lista_cobra) > comprimento_inicial:
        del lista_cobra[0]

    aumenta_cobra(lista_cobra)


    screen.blit(texto_formatado, (40,30))


    pygame.display.update()  