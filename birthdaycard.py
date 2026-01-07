import pygame
import time
import sys
pygame.init()

WIDTH = 600
HEIGHT = 600



display_surface = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("birthdaycard")
img = pygame.image.load("birthday-card-template-23.jpg")
image = pygame.transform.scale(img,(WIDTH,HEIGHT))

while True:
    font = pygame.font.SysFont("TimesNewRoman",72)
    font1 = font.render("Happy",True,(0,0,0))
    font2 = font.render("birthday",True,(0,0,0))
    display_surface.fill((255,255,255))
    display_surface.blit(image,(0,0))
    display_surface.blit(font1,(300,100))
    display_surface.blit(font2,(300,300))
    pygame.display.update()
    time.sleep(2)
    img2 = pygame.image.load("birthday-cake-6.jpg")
    image2 = pygame.transform.scale(img2,(WIDTH,HEIGHT))
    display_surface.blit(image2,(0,0))
    font3 = font.render("Wishing a bright future ahead",True,(255,0,0))
    display_surface.blit(font3,(150,300))
    pygame.display.update()
    time.sleep(2)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()


