import circleshape, constants, pygame, logger, random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        asteroid = pygame.draw.circle(screen, "White", self.position, self.radius, constants.LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        
        if self.radius < constants.ASTEROID_MIN_RADIUS:
            self.kill()
        self.kill()
        logger.log_event("asteroid_split")
        rnd_angle = random.uniform(20, 50)
        first_velocity = self.velocity.rotate(rnd_angle)
        second_velocity = self.velocity.rotate(-rnd_angle) 
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        baby1 = Asteroid(self.position.x, self.position.y, new_radius)
        baby2 = Asteroid(self.position.x, self.position.y, new_radius)
        baby1.velocity = first_velocity * 1.2
        baby2.velocity = second_velocity * 1.2