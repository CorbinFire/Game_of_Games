import time
import pygame
import random

pygame.init()
height = 5000
width = 1000
wn = pygame.display.set_mode([width,width] if width < height else [height,height])

def create_character():
    while 
running = True
while running:
    wn.fill((255,255,255))
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False