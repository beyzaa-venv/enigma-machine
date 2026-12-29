import pygame, os

qwerty = "QWERTYUIOPASDFGHJKLZXCVBNM"
enigma_machine = pygame.image.load(os.path.join("assets","EnigmaTopView.png"))
button_background = pygame.image.load(os.path.join("assets", "grey_circle.png"))
settings_icon = pygame.image.load(os.path.join("assets", "settings.png"))
window_icon = pygame.image.load(os.path.join("assets", "icon.png"))
lights_off = pygame.image.load(os.path.join("assets", "black_circle.png"))
lights_on = pygame.image.load(os.path.join("assets", "yellow_circle.png"))
blue_button = pygame.image.load(os.path.join("assets", "blue_circle.png"))
pygame.display.set_icon(window_icon)
clock = pygame.time.Clock()
buttons = pygame.sprite.Group()
setting_button_icon = pygame.sprite.GroupSingle()
setting_button = pygame.sprite.Group()
lights_button = pygame.sprite.Group()
reflectors = pygame.sprite.Group()


