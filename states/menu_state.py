from core.base_state import BaseState
import pygame as pg

class MainMenu(BaseState):
    def __init__(self, GM):
        super().__init__()
        self.font = pg.font.SysFont("arial", 40)
        self.font2 = pg.font.SysFont("arial", 20)
        self.GM = GM
    def draw(self, screen):
        title_rendered = self.font.render("Main Menu", False, "black")
        new_game = self.font2.render("New Game", False, "black")
        load_game = self.font2.render("Load Game", False, "black")
        settings = self.font2.render("Settings", False, "black")
        credits = self.font2.render("Credits", False, "black")
        screen.fill("white")
        screen.blit(title_rendered, (65, 50))
        screen.blit(new_game, (80, 115))
        screen.blit(load_game, (80, 140))
        screen.blit(settings, (80, 165))
        screen.blit(credits, (80, 190))