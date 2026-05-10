from core.base_state import BaseState
import pygame as pg

class VillageState(BaseState):
    def __init__(self, GM, place, props, sub_scenes, characters):
        super().__init__()
        self.font = pg.font.SysFont("arial", 40)
        self.GM = GM
        self.place = place
        self.props = props
        self.sub_scenes = sub_scenes
        self.characters = characters
    def draw(self, screen):
        font_rendered = self.font.render("Village State", False, "white")
        screen.fill("black")
        screen.blit(font_rendered, (65, 50))