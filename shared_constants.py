from buttonClass import *
import pygame, os
pygame.font.init()

FPS = 60
WIDTH, HEIGHT = 818, 694
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
button_bg_ = pygame.image.load(os.path.join("assets","button1.png"))
clock = pygame.time.Clock()
info_png = pygame.image.load(os.path.join("assets", "info1.png"))
gray_info = pygame.image.load(os.path.join("assets", "info.png"))
close_page_png = pygame.image.load(os.path.join("assets", "close.png"))
set_rotors_png = pygame.image.load(os.path.join("assets","setRotors.png"))
set_plugs_png = pygame.image.load(os.path.join("assets","setPlugs.png"))
settings_info_png = pygame.image.load(os.path.join("assets","settingsInfo.png"))
menu_info_png = pygame.image.load(os.path.join("assets","menuInfo.png"))
rotor_wirings_png = pygame.image.load(os.path.join("assets", "RotorWirings.png"))
sample_simulation_png = pygame.image.load(os.path.join("assets", "SampleSimulation.png"))
window_icon = pygame.image.load(os.path.join("assets", "icon.png"))
pygame.display.set_icon(window_icon)
info_button = pygame.sprite.GroupSingle()
grey_info_button = pygame.sprite.GroupSingle()
close_button = pygame.sprite.GroupSingle()
buttons2 = pygame.sprite.Group()
sim_letter_options = pygame.sprite.Group()

"""
Name: TrimmedFont
Purpose: VT323 leaves an empty gap above its letters. This class removes that gap from rendered text, so text sits
exactly where it is placed on buttons and pages.
"""
class TrimmedFont(pygame.font.Font):
    def render(self, text, antialias, colour):
        image = super().render(text, antialias, colour)
        gap = super().render("A", True, "white").get_bounding_rect().top
        return image.subsurface((0, gap, image.get_width(), image.get_height() - gap))

"""
Name: load_font
Parameters: size: integer
Returns: TrimmedFont (object)
Purpose: This function loads the font used across the program in the given size.
"""
def load_font(size):
    return TrimmedFont(os.path.join("assets", "fonts", "VT323-Regular.ttf"), size)

font = load_font(37)


"""
Name: window
Parameters: None
Returns: None
Purpose: This function fills the window with the hex colour #abd1ed.
"""
def window():
    WINDOW.fill("#abd1ed")

"""
Name: set_info
Parameters: None
Returns: None
Purpose: This function instantiates the information button that is located top left of the screen.
This buttons purpose is to open a page that will explain how the GUI works to the user.
"""
def set_info():
    info = Button(45, 35, 15, 11, info_png, (45, 45), "", font, (15, 14), "white", "white", "white")
    info_button.add(info)

"""
Name: close_page
Parameters: None
Returns: None
Purpose: This function creates a button that allows the user to return to the previous screen when clicked.
"""
def close_page():
    icon = Button(30, 30, 765, 11, close_page_png, (40, 40), "", font, (15, 14), "white", "white", "white")
    close_button.add(icon)

"""
Name: close_the_page
Parameter: nameOfThePrePage: string
Returns: None
Purpose: This function is used when a page is closed because the user pressed the exit button. It takes the previous
page's name to change the display name and ends the while loop in the function by returning False if the exit button
is pressed.
"""
def close_the_page(nameOfThePrePage):
    btn = close_button.sprites()[0]
    temp = btn.on_click()
    if temp:
        pygame.display.set_caption(nameOfThePrePage)
        return False
    else:
        return True

"""
Name: info_page
Parameters: page_name: string
Returns: None
Purpose: This function sets the page to display information relevant to that page.
"""
def info_page(page_name):
    from enigma_machine_GUI import close_the_page, close_page, set_rotors
    pygame.display.set_caption(f"Info: {page_name}")
    WINDOW.fill("#abd1ed")
    close_page()
    if page_name == "Settings":
        photo = settings_info_png
    elif page_name == "Set Rotors":
        photo = set_rotors_png
    elif page_name == "Menu":
        photo = menu_info_png
    elif page_name == "Set Plugboard":
        photo = set_plugs_png
    elif page_name == "Wirings":
        photo = rotor_wirings_png
    elif page_name == "Sample Simulation":
        photo = sample_simulation_png
    run_info = True
    while run_info:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                run_info = close_the_page(page_name)
        WINDOW.blit(photo, (0,0))
        close_button.update()
        close_button.draw(WINDOW)
        pygame.display.flip()