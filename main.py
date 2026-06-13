import pygame

pygame.init()

WIDTH = 700
HEIGHT = 500
CENTRE_X = WIDTH/2
CENTRE_Y = HEIGHT/2
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien invasion")

def load_image(path, size = None):
    img =  pygame.image.load(path).convert_alpha()
    if size:
        img = pygame.transform.scale(img, size)
    return img

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = load_image("red_spaceship.png", (70,100))
        self.rect = self.image.get_rect()
        self.speed = 5
        self.rect.x = 600
    
    
    def move(self, keys_pressed):
        if keys_pressed[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys_pressed[pygame.K_DOWN]:
            self.rect.y += self.speed
        if keys_pressed[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys_pressed[pygame.K_LEFT]:
            self.rect.x -= self.speed
        self.rect.x = max(0,min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y  = max(0,min(self.rect.y, HEIGHT - self.rect.height))

aliens = []
def create_aliens(alien_amt):
    for i in range(alien_amt):
        image = load_image("spaceship.png", (70,100))
        rect = image.get_rect()
        aliens.append(rect)

def move_aliens():
    for alien in aliens:
        alien.x += 10

player = Player()
sprites = pygame.sprite.Group()
sprites.add(player)

while True:
    pressed_keys = pygame.key.get_pressed()
    player.move(pressed_keys)  
