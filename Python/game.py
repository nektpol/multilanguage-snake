import pygame,sys,random
from pygame.math import Vector2

def getIntPosition(x):
    return int(x*CELL_SIZE)


class FRUIT:
    def __init__(self):
        self.x = random.randint(0, CELL_NUM - 1)
        self.y = random.randint(0, CELL_NUM - 1)
        self.pos = Vector2(self.x, self.y)

    def draw_fruit(self):
        fruit_rect = pygame.Rect(getIntPosition(self.pos.x), getIntPosition(self.pos.y), CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, "red", fruit_rect)

#Pygame setup
pygame.init()
CELL_SIZE = 40
CELL_NUM = 20
screen = pygame.display.set_mode((CELL_SIZE * CELL_NUM, CELL_SIZE * CELL_NUM))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
running = True

fruit = FRUIT()  # Create a fruit instance

dt = 0
player_pos = pygame.Vector2(screen.get_width() // 2, screen.get_height() // 2)
player_speed = 300  # pixels per second

while running:
    # pygame.quit() event means that the user clicked the X to close the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    

    screen.fill("brown")  # Clear the screen with brown

    # RENDER OUR GAME
    # pygame.draw.circle(screen, "green", player_pos, 20)  # Draw the player as a green circle

    # Move player with WASD keys
    keys = pygame.key.get_pressed()
    movement = pygame.Vector2(0, 0)
    if keys[pygame.K_w]:
        movement.y -= 1
    if keys[pygame.K_s]:
        movement.y += 1
    if keys[pygame.K_a]:
        movement.x -= 1
    if keys[pygame.K_d]:
        movement.x += 1

    if movement.length() > 0:
        movement = movement.normalize() * player_speed * dt
        player_pos += movement


    fruit.draw_fruit()  # Draw the fruit


    pygame.display.flip()  # Update the display

    # Set clock stuff / delta time in seconds since the last frame
    # used for frame rate independent movement (so the game runs at the same speed on different machines)
    dt = clock.tick(60) / 1000.0  # Limit to 60 FPS and get delta time in seconds








pygame.quit()