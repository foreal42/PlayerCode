import pygame as pg

pg.init()

class Player:
    def __init__(self):
        self.rect = pg.FRect(50,50,50,50)
    
    def update(self, dt):
        if pg.key.get_pressed()[pg.K_d]:
            self.rect.x += 500 * dt
        
        if pg.key.get_pressed()[pg.K_a]:
            self.rect.x -= 500 * dt

        if pg.key.get_pressed()[pg.K_s]:
            self.rect.y += 500 * dt

        if pg.key.get_pressed()[pg.K_w]:
            self.rect.y -= 500 * dt

    def render(self, display):
        pg.draw.rect(display, (255,255,255), self.rect)
