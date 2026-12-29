import pygame, sys

pygame.font.init()

"""
Name: Button
Purpose: This class is used to create buttons that can be displayed on the screen.
"""
class Button(pygame.sprite.Sprite):

    """
    Name: __init__
    Parameters: width: integer, height: integer, x: integer, y: integer, button_bg: pygame.Surface (object),
    button_scale: tuple, letter: string, font: pygame.Surface (object), dest: tuple, colour: string,
    hover_colour: string, click_colour: string
    Returns: None
    Purpose: Constructor to create a button with specified features, as defined by its parameters, when it is
    instantiated.
    """
    def __init__(self, width, height, x, y, button_bg, button_scale, letter, font, dest, colour, hover_colour,
                 click_colour):
        super().__init__()
        self.width = width
        self.height = height
        self.letter = letter
        self.dest = dest
        self.button_scale = button_scale
        self.font = font
        self.colour = colour
        self.rect = pygame.Rect(x, y, width, height)
        self.change = None

        self.button_bg = pygame.transform.scale(button_bg, button_scale)
        self.button_bg_hover = self.button_bg.copy()
        self.button_bg_click = self.button_bg.copy()

        self.text = font.render(letter.upper(), True, colour)
        self.text_hover = font.render(letter.upper(), True, hover_colour)
        self.text_click = font.render(letter.upper(), True, click_colour)

        self.button_bg.blit(self.text, dest)
        self.button_bg_hover.blit(self.text_hover, dest)
        self.button_bg_click.blit(self.text_click, dest)

        self.image = self.button_bg
        self.button_bg2 = None
        self.click_time = False


    """
    Name: on_click_keyboard
    Parameters: None
    Returns: string
    Purpose: This method checks for a collision between the button and the mouse position. If a collision is detected, 
    returns the letter associated with the button.
    """
    def on_click_keyboard(self):
        m_pos = pygame.mouse.get_pos()
        if self.rect.x <= m_pos[0] <= self.rect.x + self.width and self.rect.y <= m_pos[1] <= self.rect.y + self.height:
            return self.letter


    """
    Name: on_click
    Parameters: None
    Returns: Boolean
    Purpose: This method is really similar to on_click_keyboard, only difference being that this one returns True or 
    False depending on if a collision between the mouse and the button is detected, rather than the letter.
    """
    def on_click(self):
        m_pos = pygame.mouse.get_pos()
        if self.rect.x <= m_pos[0] <= self.rect.x + self.width and self.rect.y <= m_pos[1] <= self.rect.y + self.height:
            return True
        else:
            return False


    """
    Name: remove_button
    Parameters: None
    Returns: None
    Purpose: This method removes the button if collision is detected and mouse button is pressed.
    """
    def remove_button(self):
        m_pos = pygame.mouse.get_pos()
        if self.rect.x <= m_pos[0] <= self.rect.x + self.width and self.rect.y <= m_pos[1] <= self.rect.y + self.height and pygame.mouse.get_pressed()[0]:
            self.kill()


    """
    Name: change_background
    Parameters: input_letter: string, background: pygame.Surface (object)
    Returns: None
    Purpose: Checks if the parameter 'input_letter' matches the attribute 'self.letter' . If they match, it changes the 
    button's background surface and sets the attribute 'self.change' to "Temporary," which is needed later for the 
    update method.
    """
    def change_background(self, input_letter, background):
        if self.letter == input_letter:
            self.change = "Temporary"
            self.button_bg2 = pygame.transform.scale(background, self.button_scale)
            self.image = self.button_bg2
            self.text = self.font.render(self.letter.upper(), True, self.colour)
            self.button_bg2.blit(self.text, self.dest)
            self.click_time = pygame.time.get_ticks()


    """
    Name: change_background_permanent
    Parameters: background: pygame.Surface (object)
    Returns: None
    Purpose: Similar to `change_background`, this method updates the button's background. However, it does not check 
    for a match with `self.letter`. Instead, it directly sets `self.change` to "Permanent" for future use in the 
    update method.
    """
    def change_background_permanent(self, background):
        self.change = "Permanent"
        self.button_bg2 = pygame.transform.scale(background, self.button_scale)
        self.image = self.button_bg2
        self.text = self.font.render(self.letter.upper(), True, self.colour)
        self.button_bg2.blit(self.text, self.dest)
        self.click_time = pygame.time.get_ticks()


    """
    Name: update
    Parameters: None
    Returns: None
    Purpose: This method updates the attributes of the button depending on actions happened on the button. For example,
    if the mouse is on the button, but mouse button does not get pressed, it changes the text on the button to another
    colour to let the user now that it detects collision. If the button does get pressed, it changes the text colour to
    another colour to show the click and the collision is detected. If specific functions are called for the button, 
    for example change_background and change_background_permanent it will change the background surface of the button
    permanently or for a short time depending on the attribute 'self.change'.
    """
    def update(self):
        m_pos = pygame.mouse.get_pos()
        if self.click_time and pygame.time.get_ticks() - self.click_time >= 500:
            self.image = self.button_bg
            self.click_time = False

        if not self.click_time:
            if self.rect.x <= m_pos[0] <= self.rect.x + self.width and self.rect.y <= m_pos[1] <= self.rect.y + self.height:
                if pygame.mouse.get_pressed()[0]:
                    self.image = self.button_bg_click
                else:
                    self.image = self.button_bg_hover
            elif self.change == "Permanent":
                self.image = self.button_bg2
            else:
                self.image = self.button_bg
