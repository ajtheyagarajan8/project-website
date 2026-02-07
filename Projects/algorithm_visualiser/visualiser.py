import pygame
import random
import sys

pygame.init()
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

arr = [random.randint(10, HEIGHT) for _ in range(50)]

def draw(array, i=-1, j=-1):
    screen.fill((0, 0, 0))
    bar_width = WIDTH // len(array)

    for idx, val in enumerate(array):
        color = (255, 255, 255)
        if idx == i or idx == j:
            color = (255, 0, 0)
        pygame.draw.rect(
            screen,
            color,
            (idx * bar_width, HEIGHT - val, bar_width - 1, val)
        )

    pygame.display.update()

def bubble_sort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            draw(array, j, j + 1)
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
            yield  # pause for animation

sort_gen = bubble_sort(arr)

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    try:
        next(sort_gen)
    except StopIteration:
        pass

    draw(arr)
