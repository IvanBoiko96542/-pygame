import pygame
import random
import sys

# Ініціалізація pygame
pygame.init()

# Налаштування вікна
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Математична гра")

# Кольори
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Шрифти
font = pygame.font.SysFont("Arial", 36)

# Змінні гри
score = 0
num1 = random.randint(1, 10)
num2 = random.randint(1, 10)
answer = num1 + num2
user_input = ""
active = True

def draw_text(text, size, x, y, color=BLACK):
    font = pygame.font.SysFont("Arial", size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_surface, text_rect)

def reset_question():
    global num1, num2, answer, user_input
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    answer = num1 + num2
    user_input = ""

# Основний цикл гри
clock = pygame.time.Clock()
running = True
while running:
    screen.fill(WHITE)

    # Події
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if int(user_input) == answer:
                    score += 1
                    reset_question()
                else:
                    reset_question()
            elif event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]
            elif event.key == pygame.K_0:
                user_input += "0"
            elif event.key == pygame.K_1:
                user_input += "1"
            elif event.key == pygame.K_2:
                user_input += "2"
            elif event.key == pygame.K_3:
                user_input += "3"
            elif event.key == pygame.K_4:
                user_input += "4"
            elif event.key == pygame.K_5:
                user_input += "5"
            elif event.key == pygame.K_6:
                user_input += "6"
            elif event.key == pygame.K_7:
                user_input += "7"
            elif event.key == pygame.K_8:
                user_input += "8"
            elif event.key == pygame.K_9:
                user_input += "9"

    # Малюємо текст
    draw_text(f"Скільки буде {num1} + {num2}?", 36, WIDTH // 2, 100)
    draw_text(user_input, 36, WIDTH // 2, 200)
    draw_text(f"Рахунок: {score}", 36, WIDTH // 2, 300)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
