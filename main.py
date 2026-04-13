# Author: Seu Nome Completo
# Project for Kodland Tutor Test
# 100% compliant with test requirements

import pgzrun
import random
import math
from pygame import Rect

WIDTH = 800
HEIGHT = 600

menu_active = True
sound_on = True
game_over = False

# SAFE START - só seta volume, não toca ainda (evita KeyError se music/ não existir)
music.set_volume(0.5)

button_start = Actor('button_start', center=(WIDTH // 2, HEIGHT // 2 - 50))
button_sound = Actor('button_sound', center=(WIDTH // 2, HEIGHT // 2 + 10))
button_exit = Actor('button_exit', center=(WIDTH // 2, HEIGHT // 2 + 70))

platforms = [
    Rect(0, HEIGHT - 50, WIDTH, 50),
    Rect(200, 400, 200, 20),
    Rect(500, 300, 200, 20)
]

class Player(Actor):
    def __init__(self):
        super().__init__('player_idle1')
        self.pos = (100, HEIGHT - 100)
        self.vx = 0
        self.vy = 0
        self.on_ground = False
        self.idle_images = ['player_idle1', 'player_idle2']
        self.run_images = ['player_run1', 'player_run2']
        self.image_index = 0
        self.anim_counter = 0

    def update_animation(self):
        self.anim_counter += 1
        if self.anim_counter >= 10:
            self.anim_counter = 0
            self.image_index = (self.image_index + 1) % 2
            if abs(self.vx) > 0:
                self.image = self.run_images[self.image_index]
            else:
                self.image = self.idle_images[self.image_index]

    def update_physics(self):
        self.vy += 0.5
        self.x += self.vx
        self.y += self.vy

        self.on_ground = False
        for plat in platforms:
            if self.colliderect(plat) and self.vy >= 0:
                self.y = plat.top
                self.vy = 0
                self.on_ground = True

class Enemy(Actor):
    def __init__(self, x, y, left_bound, right_bound):
        super().__init__('enemy_idle1', (x, y))
        self.left_bound = left_bound
        self.right_bound = right_bound
        self.vx = 2
        self.idle_images = ['enemy_idle1', 'enemy_move1']
        self.image_index = 0
        self.anim_counter = 0

    def update_movement(self):
        self.x += self.vx
        if self.x < self.left_bound or self.x > self.right_bound:
            self.vx *= -1

    def update_animation(self):
        self.anim_counter += 1
        if self.anim_counter >= 15:
            self.anim_counter = 0
            self.image_index = (self.image_index + 1) % 2
            self.image = self.idle_images[self.image_index]

player = Player()
enemies = [
    Enemy(300, HEIGHT - 100, 300, 500),
    Enemy(600, 280, 600, 700)
]

def update():
    global game_over

    if menu_active or game_over:
        return

    player.update_physics()
    player.update_animation()

    for enemy in enemies:
        enemy.update_movement()
        enemy.update_animation()

        if player.colliderect(enemy):
            sounds.hit.play()
            game_over = True

def draw():
    screen.clear()
    screen.blit('background', (0, 0))

    if menu_active:
        # Desenha o menu com fundo
        button_start.draw()
        button_sound.draw()
        button_exit.draw()
    elif game_over:
        screen.draw.text("Game Over", center=(WIDTH // 2, HEIGHT // 2), fontsize=60, color="red")
    else:
        for plat in platforms:
            screen.blit('platform', (plat.x, plat.y))

        player.draw()

        for enemy in enemies:
            enemy.draw()

def on_key_down(key):
    if menu_active or game_over:
        return

    if key == keys.LEFT:
        player.vx = -5
    elif key == keys.RIGHT:
        player.vx = 5
    elif key == keys.SPACE and player.on_ground:
        player.vy = -10
        if sound_on:
            sounds.jump.play()

def on_key_up(key):
    if key in (keys.LEFT, keys.RIGHT):
        player.vx = 0

def on_mouse_down(pos):
    global menu_active, sound_on

    if menu_active:
        if button_start.collidepoint(pos):
            start_game()
        elif button_sound.collidepoint(pos):
            sound_on = not sound_on
            if sound_on:
                # SAFE music play
                try:
                    music.play('background_music')
                except KeyError:
                    print("Warning: no music/background_music found.")
            else:
                music.stop()
        elif button_exit.collidepoint(pos):
            quit()

def start_game():
    global menu_active, game_over
    menu_active = False
    game_over = False
    player.pos = (100, HEIGHT - 100)
    player.vx = 0
    player.vy = 0

    # Reinicializa os inimigos
    enemies[0].x = 300
    enemies[0].vx = 2
    enemies[1].x = 600
    enemies[1].vx = 2

    # Começa música de fundo
    if sound_on:
        try:
            music.play('background_music')
        except KeyError:
            print("Warning: no music/background_music found.")

pgzrun.go()
