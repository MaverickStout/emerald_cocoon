import pygame as pg

class Render():
    def __init__(self, screen):
        self.screen = screen

    def draw_sprite(self, surface, x, y):
        self.screen.blit(surface, (x, y))

    def draw_text(self, x, y, text_string, font_obj, color):
        surface = font_obj.render(text_string, False, color)
        self.screen.blit(surface, (x, y))