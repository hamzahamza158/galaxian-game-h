from os.path import join
import pygame
pygame.init()
import settings

def flip(sprite, flip_x, flip_y):
    return [pygame.transform.flip(i, flip_x, flip_y) for i in sprite]

def scale(sprite, scale):
    scaled_sprite = []
    for i in sprite:
        scaled_sprite.append(pygame.transform.scale_by(i, scale))

    return scaled_sprite

def load_img(dir, x, y, width, height):
    surface = pygame.Surface((width, height))
    rect = pygame.Rect((x, y, width, height))
    img = pygame.image.load(dir)
    
    surface.set_colorkey((0,0,0,0))
    surface.blit(img, (0,0), rect)
    
    return [surface]

def load_sprite_sheet(dir, width, height):
    sprite_sheet_img = pygame.image.load(dir)
    sprite_sheet_img.set_colorkey((0,0,0,0))
    
    _,_,sprite_sheet_img_width,height = sprite_sheet_img.get_rect()
    
    sprite_sheet = []
    for i in range(sprite_sheet_img_width//width):
        surface = pygame.Surface((width, height), pygame.SRCALPHA, 32)
        rect = pygame.Rect((i * width, 0, width, height))

        surface.blit(sprite_sheet_img, (0,0), rect)
        
        sprite_sheet.append(surface)
    
    
    return sprite_sheet
class Player:
    PLAYER_VEL = settings.PLAYER_VEL 
    
    PLAYER_ANIMATION = {
        'idle' : scale(load_sprite_sheet(join('pygame projects','galaxian game','player','player img.png'), 16, 16),2), 
        'explostion': scale(load_sprite_sheet(join('pygame projects','galaxian game','player','player explostion sprite sheet.png'), 16, 16),2)
    }
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vel = self.PLAYER_VEL
        self.animation_state = 'idle'
        self.animation_count = 0

    def draw(self,win):
        win.blit(self.PLAYER_ANIMATION[self.animation_state][self.animation_count], (self.x, self.y))
        
    def move_right(self, right = True):
        if right :
            self.x += self.vel
            
        else:
            self.x -= self.vel
            
    def animation_loop(self, fps, seconds):
        if seconds == fps //2:
            if self.animation_count + 1 >= len(self.PLAYER_ANIMATION[self.animation_state]):
                self.animation_count = 0
            else:
                self.animation_count += 1
    
class Bullet:
    BULLET_VEL = settings.BULLET_VEL
    BULLET_COLOR = settings.BULLET_COLOR
    BULLET_WIDTH = settings.BULLET_WIDTH
    BULLET_HEIGHT = settings.BULLET_HEIGHT
    def __init__(self, x, y, y_vel):
        self.x = x
        self.y = y
        self.y_vel = y_vel
        self.vel = self.BULLET_VEL
        
    def draw(self, win):
        pygame.draw.rect(win, self.BULLET_COLOR, (self.x, self.y, self.BULLET_WIDTH, self.BULLET_HEIGHT))
        
    def loop(self):
        self.y += (self.vel*self.y_vel)

class EnemyBullet:
    def __init__(self, x, y, x_vel, y_vel, rotation):
        self.x = x
        self.y = y
        self.rotation = rotation
        self.x_vel = x_vel
        self.y_vel = y_vel
        self.width = settings.BULLET_WIDTH
        self.height = settings.BULLET_HEIGHT
        self.surface = pygame.Surface((self.width, self.heigth), pygame.SRCALPHA, 32)
        pygame.draw.rect(self.surface, settings.BULLET_COLOR, (0,0,self.width, self.height))
    
    def draw(self,win):
        win.blit(pygame.transform.rotate(self.surface, self.rotation), (self.x, self.y))
        
    def loop(self):
        self.x += (self.x_vel)
        self.y += (self.y_vel)

class Enemy:
    ENEMY_VEL = settings.ENEMY_VEL
    def __init__(self,x, y, type):
        self.original_x = x
        self.original_y = y
        self.attacking = False
        self.x = x
        self.y = y
        self.x_vel = -1
        self.y_vel = 0
        self.type = type
        self.vel = self.ENEMY_VEL
        
        self.ENEMY_ANIMATION = {
        'explostion' : scale(load_sprite_sheet(join('pygame projects','galaxian game','enemies','enemy explotion sprite sheet.png'),16, 16),2)
        }
        
        self.ENEMY_ANIMATION['flying down'] = scale(load_img(join('pygame projects', 'galaxian game', 'enemies',f'{self.type} enemy','attacking','flying down.png'), 0, 0, 16, 16),2)
        self.ENEMY_ANIMATION['attacking left'] = scale(load_sprite_sheet(join('pygame projects', 'galaxian game', 'enemies',f'{self.type} enemy','attacking','attacking left.png'),16, 16),2)
        self.ENEMY_ANIMATION['attacking right'] = scale(load_sprite_sheet(join('pygame projects', 'galaxian game', 'enemies',f'{self.type} enemy','attacking','attacking right.png'),16, 16),2)
        
        if self.type == 'king':
            self.ENEMY_ANIMATION['idle'] = scale(load_img(join('pygame projects','galaxian game','enemies', f'{self.type} enemy', 'attacking enemy sprite sheet.png'),0,0, 16,16),2)
        else:
            self.ENEMY_ANIMATION['idle'] = scale(load_sprite_sheet(join('pygame projects','galaxian game','enemies', f'{self.type} enemy', 'flying enemy sprite sheet.png'), 16,16),2)
        self.animation_state = 'idle'
        self.animation_count = 0
        
    def draw(self, win):
        win.blit(self.ENEMY_ANIMATION[self.animation_state][self.animation_count], (self.x, self.y))
        
    def animation_loop(self, fps, seconds):
       if seconds == fps //3 or seconds == fps//3 * 2 or seconds == fps//3 * 3:
            if self.animation_count + 1 >= len(self.ENEMY_ANIMATION[self.animation_state]):
                self.animation_count = 0
            else:
                self.animation_count += 1
                
    def loop(self):

        self.x += (self.vel*self.x_vel)
        self.y += (self.vel*self.y_vel)
    
   
                