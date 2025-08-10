import pygame, sys
pygame.init()

# Настройки
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
bird = pygame.Rect(50, HEIGHT//2, 30, 30)
gravity = 0.5
bird_movement = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_movement = -10

    bird_movement += gravity
    bird.y += int(bird_movement)

    screen.fill((135, 206, 250))  # небесно-голубой фон
    pygame.draw.rect(screen, (255, 255, 0), bird)  # желтая птичка

    if bird.top <= 0 or bird.bottom >= HEIGHT:
        print("Game Over")
        pygame.quit()
        sys.exit()

    pygame.display.update()
    clock.tick(60)
