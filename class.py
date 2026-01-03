import pygame,random
pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("classes")
class Rectangle:
    def __init__(self,x,y,width,height,colour):
        self.x=x
        self.y=y
        self.w=width
        self.h=height
        self.c=colour
    def display(self):
        pygame.draw.rect(screen,self.c,(self.x,self.y,self.w,self.h))

while True:
    r=Rectangle(random.randint(0,400),random.randint(0,400),random.randint(0,400),random.randint(0,400),"yellow")