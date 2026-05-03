import pygame as pg
from core.state_manager import GameStateManager
from states.menu_state import MainMenu

def main():
    # pygame setup
    pg.init()
    screen = pg.display.set_mode((320, 240), pg.FULLSCREEN | pg.SCALED)
    clock = pg.time.Clock()
    running = True
    mm = MainMenu()

    # GM Instantiation
    GM = GameStateManager()

    # push main menu to the stack first
    GM.push(mm)
    
    while running:
        # poll for events
        # pg.QUIT event means the user clicked X to close the window
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            GM.handle_event(event)

        # fill the screen with a color for testing
        screen.fill("purple")

        # RENDER YOUR GAME HERE

        keys = pg.key.get_pressed()
        if keys[pg.K_q]:
            running = False

        # delta time is useful for calculating physics(time between frames)
        dt = (clock.tick(60)) / 1000 # limits FPS to 60

        GM.update(dt)
        GM.draw(screen)

        # flip() the display to put your work on screen (blit)
        pg.display.flip()

    pg.quit()

if __name__ == "__main__":
    main()