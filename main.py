from pygame import *
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, w, h):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (w, h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 620:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 420:
            self.rect.y += self.speed
class Enemy(GameSprite):
    direction = 'left'
    def update(self, x1, x2):
        if self.rect.x <= x1:
            self.direction = 'right'
        if self.rect.x > x2:
            self.direction = 'left'
        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
class Wall(sprite.Sprite):
    def __init__(self, color1, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color1 = color1
        self.width = wall_width
        self.height = wall_height
        self.image = Surface((self.width, self.height))
        self.image.fill((color1))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


walls = [
    Wall((191, 183, 17), 10, 0, 690, 15),
    Wall((191, 183, 17), 10, 475, 690, 15),
    Wall((191, 183, 17), 10, 10, 15, 480),
    Wall((191, 183, 17), 685, 0, 15, 490),
    Wall((191, 183, 17), 95, 370, 85, 15),
    Wall((191, 183, 17), 170, 370, 15, 120),
    Wall((191, 183, 17), 90, 0, 15, 65),
    Wall((191, 183, 17), 90, 140, 15, 75),
    Wall((191, 183, 17), 165, 0, 15, 145),
    Wall((191, 183, 17), 180, 60, 20, 15),
    Wall((191, 183, 17), 90, 205, 190, 15),
    Wall((191, 183, 17), 10, 298, 375, 15),
    Wall((191, 183, 17), 195, 275, 15, 25),
    Wall((191, 183, 17), 265, 280, 15, 20),
    Wall((191, 183, 17), 355, 0, 15, 65),
    Wall((191, 183, 17), 275, 80, 15, 140),
    Wall((191, 183, 17), 255, 130, 200, 15),
    Wall((191, 183, 17), 385, 205, 15, 180),
    Wall((191, 183, 17), 245, 298, 15, 75),
    Wall((191, 183, 17), 315, 400, 15, 90),
    Wall((191, 183, 17), 385, 380, 80, 15),
    Wall((191, 183, 17), 455, 65, 15, 240),
    Wall((191, 183, 17), 470, 65, 35, 15),
    Wall((191, 183, 17), 585, 145, 105, 15),
    Wall((191, 183, 17), 455, 295, 75, 15),
    Wall((191, 183, 17), 530, 295, 15, 190),
    Wall((191, 183, 17), 625, 355, 65, 15),
]



font.init()
font = font.Font(None, 70)
win = font.render('ПОБЕДА!', True, (255, 215, 0))



player = Player('hero.png', 100, 400, 3, 50, 50)
enemy = Enemy('cyborg.png', 600, 200, 6, 65, 65)
gold = GameSprite('treasure.png', 550, 400, 0, 65, 65)

window = display.set_mode((700, 500))
display.set_caption('Лабиринт')
clock = time.Clock()
FPS = 60

bg = transform.scale(image.load('background.jpg'), (700, 500))



mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.set_volume(0.3)
mixer.music.play()

finish = False
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.blit(bg, (0,0))
        player.update()
        enemy.update(400, 600)
        player.reset()
        enemy.reset()
        gold.reset()
        for w in walls:
            w.draw_wall()
        if sprite.collide_rect(player, enemy):
            finish = True
            mixer.music.load('kick.ogg')
            mixer.music.play()
        for w in walls:
            if sprite.collide_rect(player, w):
                finish = True
                mixer.music.load('kick.ogg')
                mixer.music.play()
        if sprite.collide_rect(player, gold):
            window.blit(win, (200, 200))
            finish = True
            mixer.music.load('money.ogg')
            mixer.music.play()


    display.update()
    clock.tick(FPS)
