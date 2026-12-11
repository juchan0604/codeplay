# -*- coding: utf-8 -*-
import pygame
import random
from tongil import *
pygame.init() # 초기화 (반드시 필요)

#화면크기 설정
screen_width = 1600
screen_height = 1000
screen = pygame.display.set_mode((screen_width, screen_height))

#화면 타이틀 (제목창)
pygame.display.set_caption(title)

big_font = pygame.font.SysFont(font, font_size[0][1])
nommal_font = pygame.font.SysFont(font, font_size[1][1])
mid_font = pygame.font.SysFont(font, font_size[2][1])
small_font = pygame.font.SysFont(font, font_size[3][1])

screen.fill((0, 0, 0))

screen.blit(big_font.render('태양계 시뮬레이터', True, (255, 255, 255)), (600, 25))
screen.blit(big_font.render('(The solor System)', True, (255, 255, 255)), (600, 75))
#pygame.draw.rect(screen, (0, 0, 255), (1200, 400, 150, 100))
#이벤트 루프 - 종료까지 대기
running = True # 실행중인지 확인

while running: #반복
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update() # 게임화면을 새로고침해줌.


#종료처리
pygame.quit()


