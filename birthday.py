import pygame
pygame.init()
WIDTH = 450
HEIGHT = 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill("#ffffff")

balloon = pygame.image.load("Birthday/images/Balloon.jpg")
cake = pygame.image.load("Birthday/images/Cake.webp")
cakey = pygame.transform.scale(cake, (225,225))
candle = pygame.image.load("Birthday/images/Candle.png")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    screen.blit(balloon, (0,0))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.fill("#ffffff")
    screen.blit(cakey, (0,0))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.fill("#ffffff")
    screen.blit(candle, (0,0))
    pygame.display.update()
    pygame.time.wait(2000)