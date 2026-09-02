import pygame
pygame.init()
WIDTH = 650
HEIGHT = 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill("#1008216C")

on = pygame.image.load("Bulb/images/bulbon.png")
off = pygame.image.load("Bulb/images/bulboff.png")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    screen.blit(on, (0,0))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.fill("#ffffff")
    screen.blit(off, (0,0))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.fill("#ffffff")