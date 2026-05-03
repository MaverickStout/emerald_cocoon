from core.base_state import BaseState
import pygame as pg

class VillageState(BaseState):
    def __init__(self, GM):
        super().__init__()
        self.font = pg.font.SysFont("arial", 40)
        self.GM = GM
    def draw(self, screen):
        font_rendered = self.font.render("Village State", False, "white")
        screen.fill("black")
        screen.blit(font_rendered, (65, 50))