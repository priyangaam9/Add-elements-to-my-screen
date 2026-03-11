import pygame
pygame.init()
WIDTH,HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Game Screen")
font = pygame.font.Font(None, 40)
text = font.render("Hello Game!", True, (255, 255, 255))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    screen.blit(text, (220, 80))
    pygame.draw.rect(screen, (0, 255, 0), (250, 150, 100, 50))
    pygame.display.update()

pygame.quit()