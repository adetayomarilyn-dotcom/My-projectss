import pygame

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Wildlife Display")

background = pygame.image.load("background.png")

background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

tiger = pygame.image.load("tiger.png")

tiger = pygame.transform.scale(tiger, (200, 200))

tiger_rect = tiger.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

heading_font = pygame.font.Font(None, 36)

fact_font = pygame.font.Font(None, 24)

heading = heading_font.render("Tiger", True, (255, 255, 255))

fact = fact_font.render("Tigers are the largest wild cats!", True, (255, 255, 255))

heading_rect = heading.get_rect(center=(SCREEN_WIDTH // 2, 30))

fact_rect = fact.get_rect(center=(SCREEN_WIDTH // 2, 470))

clock = pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, (0, 0))
    screen.blit(tiger, tiger_rect)
    screen.blit(heading, heading_rect)
    screen.blit(fact, fact_rect)

    pygame.display.flip()
    clock.tick(30)
pygame.quit

