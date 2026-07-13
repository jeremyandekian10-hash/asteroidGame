import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from button import Button
#this is my first commit ever
#im adding a text introducing myself so my name is washington and l love to code and play basketball"

def main():
    pygame.init()
    

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")

    clock = pygame.time.Clock()
    dt = 0.0


    # ---------------- MENU ----------------

    play_button = Button(
        SCREEN_WIDTH / 2 - 75,
        SCREEN_HEIGHT / 2 - 45,
        150,
        40,
        "PLAY"
    )

    menu = True

    while menu:
        screen.fill("black")

        font = pygame.font.Font(None, 80)
        title = font.render("ASTEROIDS", True, "white")
       
        screen.blit(
            title,
            (
                SCREEN_WIDTH / 2 - title.get_width() / 2,
                100
            )
        )

        play_button.draw(screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.clicked(event.pos):
                    menu = False

        pygame.display.flip()


    # ---------------- GAME ----------------

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Asteroid.containers = (asteroids, updatable, drawable)

    Player.containers = (updatable, drawable)
    player = Player(
        SCREEN_WIDTH / 2,
        SCREEN_HEIGHT / 2
    )

    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    Shot.containers = (shots, updatable, drawable)


    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


        updatable.update(dt)


        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()


        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()


        screen.fill("black")


        for sprite in drawable:
            sprite.draw(screen)


        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
