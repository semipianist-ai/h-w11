import pygame
import time
import random
import sys

pygame.init()
screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Rocket Game")
clock = pygame.time.Clock()

players_x = 200
players_y = 200

player_y = 200
enemy_x = random.randint(0, 500)
enemy_y = 0
bullet_x = 0
bullet_y = 0
bullet_active = False
enemy_active = True


keys = [False,False,False,False]

rocket = pygame.image.load("rock (1).png")
bg = pygame.image.load("bckg.png")
enemy = pygame.image.load("enemyship.png")
bullet = pygame.image.load("bullet.png")

while players_y < 600:
    screen.blit(bg,(0,0))
    screen.blit(rocket,(players_x,players_y))
    if enemy_active:
        screen.blit(enemy, (enemy_x, enemy_y))
    if bullet_active:
        screen.blit(bullet,(bullet_x,bullet_y))
        bullet_y -= 10
        if bullet_y < 0:
            bullet_active = False
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                keys[0] = True
            if event.key == pygame.K_LEFT:
                keys[1] = True
            if event.key == pygame.K_DOWN:
                keys[2] = True
            if event.key == pygame.K_RIGHT:
                keys[3] = True
            if event.key == pygame.K_SPACE and not bullet_active:
                bullet_active = True
                bullet_x = players_x + 20
                bullet_y = players_y
        if bullet_active and enemy_active:
            bullet_rect = pygame.Rect(bullet_x, bullet_y, bullet.get_width(), bullet.get_height())
            enemy_rect = pygame.Rect(enemy_x, enemy_y, enemy.get_width(), enemy.get_height())
            if bullet_rect.colliderect(enemy_rect):
                    enemy_active = False
                    bullet_active = False
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                keys[0] = False
            if event.key == pygame.K_LEFT:
                keys[1] = False
            if event.key == pygame.K_DOWN:
                keys[2] = False
            if event.key == pygame.K_RIGHT:
                keys[3] = False

    if keys[0] and players_y > 0:
        players_y -= 7
    if keys[1] and players_x > 0:
        players_x -= 7
    if keys[2] and players_y < 500:
        players_y += 7
    if keys[3] and players_x < 500:
        players_x += 7

    players_y += 5
    clock.tick(30)

    player_y += 5
    enemy_y += 5
    if enemy_y > 600:
      enemy_y = 0
      enemy_x = random.randint(0, 500)

print("Game Over")
pygame.quit()
