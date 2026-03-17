import pygame,sys,random
from pygame.math import Vector2

CELL_SIZE = 40
CELL_NUM = 20

def getIntPosition(x):
    return int(x*CELL_SIZE)

class FRUIT:
    def __init__(self):
        self.randomize()  # Initialize the fruit's position randomly

    def draw_fruit(self):
        fruit_rect = pygame.Rect(getIntPosition(self.pos.x), getIntPosition(self.pos.y), CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, "red", fruit_rect)

    def randomize(self):
        self.x = random.randint(0, CELL_NUM - 1)
        self.y = random.randint(0, CELL_NUM - 1)
        self.pos = Vector2(self.x, self.y)

class SNAKE:
    def __init__(self):
        self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]
        self.direction = Vector2(1, 0)
        self.new_block = False

    def draw_snake(self):
        for block in self.body:
            block_rect = pygame.Rect(getIntPosition(block.x), getIntPosition(block.y), CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, "green", block_rect)

    def move_snake(self):
        if self.new_block:
            body_copy = self.body[:]  # Copy the entire body
            body_copy.insert(0, body_copy[0] + self.direction)  # Add new head based on the current direction
            self.body = body_copy[:]  # Update the body with the new positions
            self.new_block = False  # Reset the new_block flag
        else:
            body_copy = self.body[:-1]  # Copy the body except the last segment
            body_copy.insert(0, body_copy[0] + self.direction)  # Add new head based on the current direction
            self.body = body_copy[:]  # Update the body with the new positions

    def add_block(self):
        self.new_block = True

class MAIN:
    def __init__(self):
        self.snake = SNAKE()
        self.fruit = FRUIT()

    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()

    def draw_elements(self):
        self.fruit.draw_fruit()
        self.snake.draw_snake()

    def check_collision(self):
        # Check if the snake has eaten the fruit
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize()  # Move the fruit to a new random position
            self.snake.add_block()  # Add a new block to the snake's body

    def check_fail(self):
        # Check if the snake has collided with the walls
        if not (0 <= self.snake.body[0].x < CELL_NUM) or not (0 <= self.snake.body[0].y < CELL_NUM):
            self.game_over()

        # Check if the snake has collided with itself
        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                self.game_over()

    def game_over(self):
        print("Game Over!")
        pygame.quit()
        sys.exit()

main_game = MAIN()  # Create an instance of the MAIN class

#Pygame setup
pygame.init()

screen = pygame.display.set_mode((CELL_SIZE * CELL_NUM, CELL_SIZE * CELL_NUM))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
running = True

dt = 0

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE, 150)  # Set a timer to trigger the SCREEN_UPDATE event every 150 milliseconds

while running:
    # pygame.quit() event means that the user clicked the X to close the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == SCREEN_UPDATE:
            main_game.update()  # Update the game state (move the snake)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                if main_game.snake.direction.y != 1:  # Prevent the snake from reversing direction
                    main_game.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_DOWN:
                if main_game.snake.direction.y != -1:  # Prevent the snake from reversing direction
                    main_game.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_LEFT:
                if main_game.snake.direction.x != 1:  # Prevent the snake from reversing direction
                    main_game.snake.direction = Vector2(-1, 0)
            if event.key == pygame.K_RIGHT:
                if main_game.snake.direction.x != -1:  # Prevent the snake from reversing direction
                    main_game.snake.direction = Vector2(1, 0)

    screen.fill("brown")  # Clear the screen with brown
    main_game.draw_elements()  # Draw the fruit and snake

    pygame.display.flip()  # Update the display

    # Set clock stuff / delta time in seconds since the last frame
    # used for frame rate independent movement (so the game runs at the same speed on different machines)
    dt = clock.tick(60) / 1000.0  # Limit to 60 FPS and get delta time in seconds








pygame.quit()