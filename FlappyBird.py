import pygame
from sys import exit
import random

GAME_WIDTH = 360
GAME_HEIGHT = 640

#bird class
bird_x = GAME_WIDTH /8
bird_y = GAME_HEIGHT /2
bird_width = 34
bird_height = 24

class Bird(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self, bird_x, bird_y, bird_width, bird_height)
        self.img = img

#pipe class
pipe_x = GAME_WIDTH
pipe_y = 0
pipe_width = 64
pipe_height = 512

class Pipe(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self, pipe_x, pipe_y, pipe_width, pipe_height)
        self.img = img
        self.passed = False

    
background_img = pygame.image.load("flappybirdbg.png")
bird_img = pygame.image.load("flappybird.png")
bird_img = pygame.transform.scale(bird_img, (bird_width, bird_height))
top_pipe_img = pygame.image.load("toppipe.png")
bottom_pipe_img = pygame.image.load("bottompipe.png")
top_pipe_img = pygame.transform.scale(top_pipe_img, (pipe_width, pipe_height))
bottom_pipe_img = pygame.transform.scale(bottom_pipe_img, (pipe_width, pipe_height))

#game logic
bird = Bird(bird_img)
pipes = []
velocity_x = -2
velocity_y = 0
gravity = 0.4
score = 0
game_over = False
game_started = False

def draw_text_with_outline(text, font, color, outline_color, center_pos):
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=center_pos)
    outline = font.render(text, True, outline_color)
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        screen.blit(outline, (rect.x + dx, rect.y + dy))
    screen.blit(surface, rect)

def draw_background(is_menu=False):
    screen.blit(background_img, (0, 0))
    screen.blit(bird.img, (bird.x, bird.y))

    if is_menu:
        pygame.draw.rect(screen, "black", button_rect, border_radius= 35)
        font = pygame.font.SysFont("Pixelify Sans", 25)
        text = font.render("Play", True, "white")
        screen.blit(text, (button_rect.centerx - text.get_width()//2, button_rect.centery - text.get_height()//2))

        title_font = pygame.font.Font("PixelifySans-VariableFont_wght.ttf", 50)
        draw_text_with_outline("Flappy Bird", title_font, "white", "black", (GAME_WIDTH / 2, GAME_HEIGHT / 2 - 55))
    else:
        for pipe in pipes:
            screen.blit(pipe.img, pipe) 
        
        text_surface = pygame.font.SysFont("Pixelify Sans", 45).render(str(int(score)), True, "white")
        screen.blit(text_surface, (GAME_WIDTH /2 - text_surface.get_width() /2, 20))
        if game_over:
            game_over_font = pygame.font.Font("PixelifySans-VariableFont_wght.ttf", 45)
            draw_text_with_outline("Game Over", game_over_font, "red", "black", (GAME_WIDTH / 2, GAME_HEIGHT / 2))
    
    
def move():
    global velocity_y, score, game_over
    velocity_y += gravity
    bird.y += velocity_y
    bird.y = max(bird.y, 0)

    if bird.y > GAME_HEIGHT:
        game_over = True
        return
    
    for pipe in pipes:
        pipe.x += velocity_x

        if pipe in pipes and pipe.x + pipe.width < bird.x and not pipe.passed:
            score += 0.5
            pipe.passed = True

        if bird.colliderect(pipe):
            game_over = True
            return
           

    while len(pipes) > 0 and pipes[0].x < -pipe_width:
        pipes.pop(0)
    
def create_pipes():
    random_y = pipe_y - pipe_height /4 - random.random() * (pipe_height /2)
    opening_space = GAME_HEIGHT /4

    top_pipe = Pipe(top_pipe_img)
    top_pipe.y = random_y
    pipes.append(top_pipe)

    bottom_pipe = Pipe(bottom_pipe_img)
    bottom_pipe.y = top_pipe.height + opening_space + top_pipe.y
    pipes.append(bottom_pipe)

    print(len(pipes))


pygame.init()
screen = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
create_pipes_timer = pygame.USEREVENT + 0
pygame.time.set_timer(create_pipes_timer, 1500)
button_rect = pygame.Rect(GAME_WIDTH /2 - 27, GAME_HEIGHT /2 - 10, 70, 35)

while True: # Game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if not game_started:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    game_started = True
                    bird.y = bird_y
                    velocity_y = 0
                    pipes.clear()
                    score = 0
                    game_over = False

        else:
            if event.type == create_pipes_timer and not game_over:
                create_pipes()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_x, pygame.K_UP):
                    velocity_y = -6

                    if game_over:
                        bird.y = bird_y
                        velocity_y = 0
                        pipes.clear()
                        score = 0
                        game_over = False
                        game_started = False

    if not game_started:
        draw_background(is_menu=True)
    else:
        if not game_over:
            move()
        draw_background()

    pygame.display.update()
    clock.tick(60)
