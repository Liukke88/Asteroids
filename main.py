import pygame, player, constants, asteroid, asteroidfield, sys, shot
from logger import log_state, log_event

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    x = constants.SCREEN_WIDTH / 2
    y = constants.SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    shot.Shot.containers = (shots, updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    player.Player.containers = (updatable, drawable)
    player_ship = player.Player(x, y)
    asteroid_field = asteroidfield.AsteroidField()
    

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for aste in asteroids:
            if aste.collides_with(player_ship):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for sho in shots:
                if aste.collides_with(sho):
                    log_event("asteroid_shot")
                    aste.split()
                    sho.kill()
        for drawi in drawable:
            drawi.draw(screen)
        pygame.display.flip()
        dt = (clock.tick(60) / 1000)

if __name__ == "__main__":
    main()
