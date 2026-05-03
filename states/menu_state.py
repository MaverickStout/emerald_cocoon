from core.base_state import BaseState
import pygame as pg

class MainMenu(BaseState):
    def __init__(self):
        super().__init__()
        self.font = pg.font.SysFont("arial", 40)
    def handle_event(self, event):
        pass
    def draw(self, screen):
        font_rendered = self.font.render("Main Menu", False, "black")
        screen.blit(font_rendered, (65, 50))