from core.base_state import BaseState
from .village_state import VillageState as VS
import pygame as pg

class MainMenu(BaseState):
    def __init__(self, GM):
        super().__init__()
        self.font = pg.font.SysFont("arial", 40)
        self.GM = GM
        self.VS = VS(GM)
    def handle_event(self, event):
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_RETURN:
                self.GM.switch(self.VS)
    def draw(self, screen):
        font_rendered = self.font.render("Main Menu", False, "black")
        screen.fill("white")
        screen.blit(font_rendered, (65, 50))