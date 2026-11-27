# -*- coding: utf-8 -*-
import pygame
import math
pygame.init() # 초기화 (반드시 필요)

#화면크기 설정
screen = pygame.display.set_mode((1600, 700))

#화면 타이틀 (제목창)
pygame.display.set_caption('우주는 이제 재배맨이 지배한다!!!')

# Windows 기본 한글 폰트 (맑은 고딕)
font = pygame.font.SysFont('malgungothic', 28)
small_font = pygame.font.SysFont('malgungothic', 20)

screen.fill((30, 30, 40))
# pygame.draw.rect(screen, (150, 150, 150), (300, 150, 150, 100))
# pygame.draw.rect(screen, (255, 165, 0), (600, 150, 150, 100))
# pygame.draw.rect(screen, (178, 255, 89), (900, 150, 150, 100))
# pygame.draw.rect(screen, (255, 140, 0), (1200, 150, 150, 100))
# pygame.draw.rect(screen, (210, 105, 30), (300, 400, 150, 100))
# pygame.draw.rect(screen, (210, 180, 140), (600, 400, 150, 100))
# pygame.draw.rect(screen, (0, 255, 255), (900, 400, 150, 100))
# pygame.draw.rect(screen, (0, 0, 255), (1200, 400, 150, 100))
pygame.draw.line(screen, (255, 255, 255), (100, 350), (1550, 350), 2)
pygame.draw.line(screen, (255, 255, 255), (200, 350), (200, 500), 2)
pygame.draw.line(screen, (255, 255, 255), (350, 350), (350, 200), 2)
pygame.draw.line(screen, (255, 255, 255), (475, 350), (475, 500), 2)
pygame.draw.line(screen, (255, 255, 255), (600, 350), (600, 200), 2)
pygame.draw.line(screen, (255, 255, 255), (800, 350), (800, 500), 2)
pygame.draw.line(screen, (255, 255, 255), (1000, 350), (1000, 200), 2)
pygame.draw.line(screen, (255, 255, 255), (1250, 350), (1250, 500), 2)
pygame.draw.line(screen, (255, 255, 255), (1550, 350), (1550, 200), 2)
pygame.draw.circle(screen, (255, 255, 0), (100, 350), 25)
pygame.draw.circle(screen, (150, 150, 150), (200, 350), 25)
pygame.draw.circle(screen, (255, 165, 0), (350, 350), 25)
pygame.draw.circle(screen, (178, 255, 89), (475, 350), 25)
pygame.draw.circle(screen, (255, 140, 0), (600, 350), 25)
pygame.draw.circle(screen, (210, 105, 30), (800, 350), 25)
pygame.draw.circle(screen, (210, 180, 140), (1000, 350), 25)
pygame.draw.circle(screen, (0, 255, 255), (1250, 350), 25)
pygame.draw.circle(screen, (0, 0, 255), (1550, 350), 25)
screen.blit(font.render('수성', True, (255, 255, 255)), (170, 530))
screen.blit(font.render('금성', True, (255, 255, 255)), (320, 150))
screen.blit(font.render('지구', True, (255, 255, 255)), (445, 530))
screen.blit(font.render('화성', True, (255, 255, 255)), (570, 150))
screen.blit(font.render('목성', True, (255, 255, 255)), (770, 530))
screen.blit(font.render('토성', True, (255, 255, 255)), (970, 150))
screen.blit(font.render('천왕성', True, (255, 255, 255)), (1210, 530))
screen.blit(font.render('해왕성', True, (255, 255, 255)), (1500, 150))

#이벤트 루프 - 종료까지 대기
running = True # 실행중인지 확인

while running: #반복
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update() # 게임화면을 새로고침해줌.


#종료처리
pygame.quit()