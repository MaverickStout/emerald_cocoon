import pygame as pg

class Render():
    def __init__(self, screen):
        self.screen = screen

    def draw_sprite(self, surface, x, y):
        self.screen.blit(surface, (x, y))