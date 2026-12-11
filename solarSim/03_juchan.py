# -*- coding: utf-8 -*-
import pygame
import math
from tongil import *
pygame.init() # 초기화 (반드시 필요)

#화면크기 설정
screen = pygame.display.set_mode((1600, 1000))

#화면 타이틀 (제목창)
pygame.display.set_caption(title)

# Windows 기본 한글 폰트 (맑은 고딕)

big_font = pygame.font.SysFont(font, font_size[0][1])
nommal_font = pygame.font.SysFont(font, font_size[1][1])
mid_font = pygame.font.SysFont(font, font_size[2][1])
small_font = pygame.font.SysFont(font, font_size[3][1])

screen.fill((0, 0, 0))
# pygame.draw.rect(screen, (150, 150, 150), (300, 150, 150, 100))
# pygame.draw.rect(screen, (255, 165, 0), (600, 150, 150, 100))
# pygame.draw.rect(screen, (178, 255, 89), (900, 150, 150, 100))
# pygame.draw.rect(screen, (255, 140, 0), (1200, 150, 150, 100))
# pygame.draw.rect(screen, (210, 105, 30), (300, 400, 150, 100))
# pygame.draw.rect(screen, (210, 180, 140), (600, 400, 150, 100))
# pygame.draw.rect(screen, (0, 255, 255), (900, 400, 150, 100))
# pygame.draw.rect(screen, (0, 0, 255), (1200, 400, 150, 100))
pygame.draw.line(screen, (100, 100, 100), (100, 600), (1550, 600), 2)
pygame.draw.line(screen, (line_color), (200, 600), (200, 750), 2)
pygame.draw.line(screen, (line_color), (350, 600), (350, 450), 2)
pygame.draw.line(screen, (line_color), (475, 600), (475, 750), 2)
pygame.draw.line(screen, (line_color), (600, 600), (600, 450), 2)
pygame.draw.line(screen, (line_color), (800, 600), (800, 750), 2)
pygame.draw.line(screen, (line_color), (1000, 600), (1000, 450), 2)
pygame.draw.line(screen, (line_color), (1250, 600), (1250, 750), 2)
pygame.draw.line(screen, (line_color), (1550, 600), (1550, 450), 2)
pygame.draw.circle(screen, (255, 140, 0), (100, 600), 25)
pygame.draw.circle(screen, (planets_color[0][1]), (200, 600), 25)
pygame.draw.circle(screen, (planets_color[1][1]), (350, 600), 25)
pygame.draw.circle(screen, (planets_color[2][1]), (475, 600), 25)
pygame.draw.circle(screen, (planets_color[3][1]), (600, 600), 25)
pygame.draw.circle(screen, (planets_color[4][1]), (800, 600), 25)
pygame.draw.circle(screen, (planets_color[5][1]), (1000, 600), 25)
pygame.draw.circle(screen, (planets_color[6][1]), (1250, 600), 25)
pygame.draw.circle(screen, (planets_color[7][1]), (1550, 600), 25)
screen.blit(nommal_font.render('수성', True, (255, 255, 255)), (170, 780))
screen.blit(nommal_font.render('금성', True, (255, 255, 255)), (320, 380))
screen.blit(nommal_font.render('지구', True, (255, 255, 255)), (445, 780))
screen.blit(nommal_font.render('화성', True, (255, 255, 255)), (570, 380))
screen.blit(nommal_font.render('목성', True, (255, 255, 255)), (770, 780))
screen.blit(nommal_font.render('토성', True, (255, 255, 255)), (970, 380))
screen.blit(nommal_font.render('천왕성', True, (255, 255, 255)), (1210, 780))
screen.blit(nommal_font.render('해왕성', True, (255, 255, 255)), (1500, 380))
screen.blit(big_font.render('태양계 행성들의 거리 비교', True, (255, 255, 255)), (50, 25))
screen.blit(small_font.render('태양부터 해성까지의 거리를 km로 나타냈습니다.', True, (255, 255, 255)), (50, 100))
screen.blit(small_font.render('가장 가까운 행성인 수성부터 가장 먼 해성인 해왕성까지 거리를 한눈에 볼 수 있어요.', True, (255, 255, 255)), (50, 130))
screen.blit(small_font.render('지구에서 우주선을 타고 시속 100km로 갔을 때 도착하는 데 걸리는 시간도 나와 있습니다.', True, (255, 255, 255)), (50, 160))
screen.blit(small_font.render('약57,900,000km', True, (255, 255, 255)), (150, 830))
screen.blit(small_font.render('104년', True, (255, 255, 255)), (170, 860))
screen.blit(small_font.render('약108,000,000km', True, (255, 255, 255)), (300, 300))
screen.blit(small_font.render('48년', True, (255, 255, 255)), (330, 330))
screen.blit(small_font.render('약149,600,000km', True, (255, 255, 255)), (425, 830))
screen.blit(small_font.render('출발점', True, (255, 255, 255)), (445, 860))
screen.blit(small_font.render('약227,900,000km', True, (255, 255, 255)), (550, 300))
screen.blit(small_font.render('89년', True, (255, 255, 255)), (570, 330))
screen.blit(small_font.render('약778,500,000km', True, (255, 255, 255)), (750, 830))
screen.blit(small_font.render('717년', True, (255, 255, 255)), (770, 860))
screen.blit(small_font.render('약1,433,500,000km', True, (255, 255, 255)), (950, 300))
screen.blit(small_font.render('1,464년', True, (255, 255, 255)), (970, 330))
screen.blit(small_font.render('약2,872,500,000km', True, (255, 255, 255)), (1190, 830))
screen.blit(small_font.render('3,106년', True, (255, 255, 255)), (1210, 860))
screen.blit(small_font.render('약4,495,100,000km', True, (255, 255, 255)), (1450, 300))
screen.blit(small_font.render('4,958년', True, (255, 255, 255)), (1500, 330))
#이벤트 루프 - 종료까지 대기
running = True # 실행중인지 확인

while running: #반복
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update() # 게임화면을 새로고침해줌.


#종료처리
pygame.quit()