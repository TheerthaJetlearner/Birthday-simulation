import pygame,time
pygame.init()

HEIGHT = 600
WIDTH = 600

screen = pygame.display.set_mode((500,500))

image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Birthday animation/images/birthday1.png")
image = pygame.transform.scale(image,(WIDTH-100,HEIGHT))
screen.blit(image,(0,0))

font = pygame.font.SysFont("Arial",35)
text = font.render("Happy ",True, "blue")
screen.blit(text,(180,200))

texti = font.render("Birthday!!!",True, "blue")
screen.blit(texti,(180,250))

pygame.display.update()

time.sleep(10)

screen.fill("white")

imagei = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Birthday animation/images/birthday2.png")
imagei = pygame.transform.scale(imagei,(WIDTH-100,HEIGHT))
screen.blit(imagei,(0,0))

pygame.display.update()

time.sleep(10)

imageii = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Birthday animation/images/birthday3.png")
imageii = pygame.transform.scale(imageii,(WIDTH-100,HEIGHT))
screen.blit(imageii,(0,0))

pygame.display.update()
