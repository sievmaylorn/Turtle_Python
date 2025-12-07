import pygame
import math

pygame.init()
screen = pygame.display.set_mode((800, 800))
screen.fill((0, 0, 0))
pygame.display.set_caption("Fast Heart")

# draw heart lines
for i in range(600):
    t = i / 50

    x = 16 * math.sin(t)**3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)

    x2 = 16 * math.sin(t + 3.14)**3
    y2 = 13 * math.cos(t + 3.14) - 5 * math.cos(2*(t + 3.14)) - \
         2 * math.cos(3*(t + 3.14)) - math.cos(4*(t + 3.14))

    pygame.draw.line(screen, (255, 0, 0),
                     (x * 20 + 400, -y * 20 + 400),
                     (x2 * 20 + 400, -y2 * 20 + 400), 1)

pygame.display.flip()

# keep window open
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
