import levels
import pygame
import elements
pygame.init()
import settings


WIN = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT)) 
pygame.display.set_caption('Galaxian by Hamza Alabd')

# def enemy_attack(enemies):
#     for enemy in enemies:
#         enemy.y_vel = 1
        
def check_enemy_collisons(enemies, player_bullets, player):
    if player_bullets:
        bullet = player_bullets[0]
        for enemy in enemies:
            if bullet.x >= enemy.x and bullet.x < enemy.x + 32:
                if bullet.y >= enemy.y and bullet.y < enemy.y + 32:
                    enemy.animation_state = 'explostion'
                    return enemies.index(enemy)
                
            if enemy.x >= player.x and enemy.x < player.x +  32:
                if enemy.y > player.x and enemy.y <= player.y + 32:
                    player.state = 'explotion'
                    enemy.state = 'explotion'
                    return enemies.index(enemy)

            
def move_enemy(enemies):
    for enemy in enemies:
        if enemy.x + 32 > settings.WIDTH:
            for enemy in enemies:
                enemy.x_vel = -1
            
        if enemy.x < 0:
            for enemy in enemies:
                enemy.x_vel = 1

def respawn_enemies(level, x, y):
    first_x = 0
    first_y = 0
    
    chips = []
    
    for chip_symbol in level:
        if chip_symbol != 0:
            chips.append(elements.Enemy(first_x, first_y, settings.ENEMY_SYMPOLS_CHIP_COLORS[str(chip_symbol)]))
    
        first_x += 32
        
        if first_x + 1 > 32*10:
            first_x = 0
            first_y += 32
            
    for chip in chips:
        chip.x += x
        chip.y += y
        chip.original_x += x
        chip.original_y += y
        
    return chips

def draw(win, player, player_bullets, enemy_chips):
    win.fill(settings.BG_COLOR) 
    
    for enemy in enemy_chips:
        enemy.draw(win)
    
    for bullet in player_bullets:
        bullet.draw(win)
    player.draw(win)
    
    pygame.display.update()

def main(win):
    run = True 
    clock = pygame.time.Clock()
    
    current_level = 0
    level = levels.levels[current_level]
    
    player = elements.Player(settings.WIDTH//2 - 32, settings.HEIGHT- 32)
    
    enemy_chips = respawn_enemies(level, 0, 0)
    
    player_bullets = []
    seconds = 0
    
    atttack_timer = 0
    attacking = False
    while run:
        seconds += 1
        atttack_timer += 1
        if atttack_timer >= settings.FPS*6:
            atttack_timer = 0
            attacking = True
        if seconds > settings.FPS + 1:
            seconds = 0
            
        clock.tick(settings.FPS) 
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                run = False
                break
       
        if pygame.key.get_pressed()[pygame.K_RIGHT]:
            if player.x + 32 + player.vel < settings.WIDTH:
                player.move_right(True)
        if pygame.key.get_pressed()[pygame.K_LEFT]:
            if player.x - player.vel > 0 :
                player.move_right(False)
        if pygame.key.get_pressed()[pygame.K_SPACE]:
            if len(player_bullets) < 1 :
                player_bullets.append(elements.Bullet(player.x + 32//2 - settings.BULLET_WIDTH, player.y, -1))
        
           
        for bullet in player_bullets:
            bullet.loop()
            if bullet.y < 0 :
                player_bullets = []
            
        move_enemy(enemy_chips)
        for enemy in enemy_chips:
            enemy.animation_loop(settings.FPS, seconds)
            enemy.loop()
            
       
        enemy_index = check_enemy_collisons(enemy_chips, player_bullets, player)
        if enemy_index :
            player_bullets = []

        for enemy in enemy_chips:
            if enemy.animation_state == 'explostion':
                if enemy.animation_count + 1 >= len(enemy.ENEMY_ANIMATION[enemy.animation_state]):
                    enemy_chips.pop(enemy_chips.index(enemy))
        if player.animation_state == 'explostion':
            if player.animation_count + 1 > len(player.PLAYER_ANIMATION[player.animation_state]):
                print('destroyed')
        if len(enemy_chips) == 0:
            current_level += 1
            level = levels.levels[current_level]   
            enemy_chips = respawn_enemies(level, 0,0)
             
        
        player.animation_loop(settings.FPS, seconds)
        draw(win, player, player_bullets, enemy_chips)
        
    pygame.quit()
    
if __name__ == '__main__':
    main(WIN)