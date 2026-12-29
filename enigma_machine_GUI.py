from GUI_constants import *
from shared_constants import *
from enigma_machine import *
from rotor_constants import *


"""
Name: window
Parameters: None
Returns: None
Purpose: This function fills the window with the picture/surface of the Enigma Machine.
"""
def window():
    WINDOW.blit(enigma_machine, (0, 0))


"""
Name: setup_buttons
Parameters: None
Returns: None
Purpose: This function instantiates the buttons for the keyboard displayed on the screen, which are connected 
to the Enigma Machine. These buttons allow users to input letters directly through the GUI, later these inputs are 
taken to the Enigma Machine. So these buttons enable users to interact with the keyboard of the Enigma Machine through 
the GUI. This function also adds these buttons to a sprite group for managing display and updates.
"""
def setup_buttons():
    i = 1
    for letter in "QWERTZUIO":
        btn = Button(50, 50, ((60 + 16) * i) + 17, 470, button_background , (50, 50), letter, font, (15, 14), "black", "red", "blue")
        buttons.add(btn)
        i += 1
    i = 1
    for letter in "ASDFGHJK":
        btn = Button(50, 50, (((60 + 16) * i) + 39), 540, button_background, (50, 50), letter, font, (15, 14),"black", "red", "blue")
        buttons.add(btn)
        i += 1
    i = 1
    for letter in "PYXCVBNML":
        btn = Button(50, 50,(((60 + 16) * i) - 9), 616, button_background, (50, 50), letter, font, (15, 14), "black", "red", "blue")
        buttons.add(btn)
        i += 1

    settings = Button(45, 35, 15, 11, settings_icon, (50, 50), "", font, (15, 14), "white", "white", "white")
    setting_button_icon.add(settings)


"""
Name: reflector_options
Parameters: None
Returns: None
Purpose: This function instantiates the buttons for the reflector options, the user can select one of these options as 
the reflector that is gonna be used during the encryption/decryption process.
"""
def reflector_options():
    i = 1
    letters = ["A","B", "C"]
    for letter in letters:
        btn = Button(50, 50, 660, (50 * i * 1.2) + 10, button_background, (50, 50), letter, font, (15, 14), "black", "red", "blue")
        reflectors.add(btn)
        i += 1

"""
Name: set_lights
Parameters: None
Returns: None
Purpose: Similar to function setup_buttons(), this function  creates buttons for the lights of the Enigma Machine. 
However, unlike setup_buttons(), these buttons don't react to mouse clicks or when a mouse collision is detected.
Since they are lights of the enigma machine, they light up to show the result of the encryption/decryption process, 
and not direct user interactions.
"""
def set_lights():
    i = 1
    for letter in "QWERTZUIO":
        btn = Button(45, 45, ((60 + 16) * i) + 16, 235, lights_off, (45, 45), letter, font, (15, 14), "white",
                   "white", "white")
        lights_button.add(btn)
        i += 1
    i = 1
    for letter in "ASDFGHJK":
        btn = Button(45, 45, (((60 + 16) * i) + 39), 300, lights_off, (45, 45), letter, font, (15, 14), "white",
                   "white", "white")
        lights_button.add(btn)
        i += 1
    i = 1
    for letter in "PYXCVBNML":
        btn = Button(45, 45, (((60 + 16) * i) - 9), 360, lights_off, (45, 45), letter, font, (15, 14), "white",
                   "white", "white")
        lights_button.add(btn)
        i += 1

"""
Name: settings_buttons
Parameters: button_bg_: pygame.Surface (object)
Returns: None
Purpose: This function instantiates the buttons in the settings Menu.
"""
def settings_buttons(button_bg_):
    names = ["Set Plugboard", "Set Rotors", "Return Menu"]
    for i in range(3):
        btn = Button(200, 120 , 264 , 100 + (125 * i * 1.35), button_bg_ , (280, 150) , names[i], font, (37 ,60), "white", "red", "blue")
        setting_button.add(btn)

"""
Name: plugboard_buttons
Parameters: plugboard_button: sprite.Group (Object), reset_button: sprite.Group (Object), posy: integer
Returns: None
Purpose: This function instantiates the buttons for the "Set Plugboard" page. These buttons include a keyboard and 
a reset button.
"""
def plugboard_buttons(plugboard_button, reset_button, posy):
    i = 1
    for letter in "ABCDEFGHI":
        btn = Button(50, 50, ((60 + 16) * i) + 17, posy, button_background, (50, 50), letter, font, (15, 14), "black",
                   "red", "blue")
        plugboard_button.add(btn)
        i += 1
    i = 1
    for letter in "JKLMNOPQ":
        btn = Button(50, 50, (((60 + 16) * i) + 39), posy + 70, button_background, (50, 50), letter, font, (15, 14), "black",
                   "red", "blue")
        plugboard_button.add(btn)
        i += 1
    i = 1
    for letter in "RSTUVWXYZ":
        btn = Button(50, 50, (((60 + 16) * i) - 9), posy + 150, button_background, (50, 50), letter, font, (15, 14), "black",
                   "red", "blue")
        plugboard_button.add(btn)
        i += 1


    reset = Button(200, 100, 320 , 585, button_bg_, (150, 75), "Reset", font, (35, 25), "white", "red", "blue")
    reset_button.add(reset)

"""
Name: rotor_names
Parameters: rotor_name: sprite.Group (Object)
Returns: None
Purpose: This function creates the buttons for the available rotor options. These buttons are later displayed in the "Set
Rotors" page.
"""
def rotor_names(rotor_name):
    i = 1
    rotors = ["I", "II", "III", "IV", "V"]
    font = load_font(31)
    for rotor in rotors:
        btn = Button(50, 50, ((60 + 16) * i) + 150, 275, button_background, (50, 50), rotor, font, ((50 - font.size(rotor)[0]) // 2, 14), "black",
                   "red", "blue")
        rotor_name.add(btn)
        i += 1


"""
Name: selection_buttons_setRotors
Parameters: rotorname: string, letter: string, notch: string, sprite: sprite.Group (Object), count: integer
Returns: None
Purpose: This function creates the buttons that will show the selected rotor settings so the user can see them.
"""
def selection_buttons_setRotors(rotorname, letter, notch, sprite, count):
    font = load_font(31)
    btn = Button(50, 50, (35 + 50 * count * 3.25), 110, blue_button, (43, 43), rotorname, font, ((43 - font.size(rotorname)[0]) // 2, 14), "#345beb",
           "#345beb", "#345beb")
    sprite.add(btn)
    btn = Button(50, 50, (35 + 50 * count * 3.25), 155, blue_button, (43, 43), letter, font, (15, 14),
               "#345beb",
               "#345beb", "#345beb")
    sprite.add(btn)
    btn = Button(40, 40, (35 + 50 * count * 3.25), 205, blue_button, (43, 43), notch, font, (15, 14),
               "#345beb","#345beb" , "#345beb")
    sprite.add(btn)

"""
Name: gray_info_btn
Parameters: None
Returns: None
Purpose: This function creates the buttons that will show the rotor & reflector wirings so the user will be able to see
them.
"""
def gray_info_btn():
    info = Button(45, 35, 17.5, 75, gray_info, (45, 45), "", font, (15, 14), "white", "white", "white")
    grey_info_button.add(info)

"""
Name: main
Parameters: the_plugboard: None or Object
Returns: None
Purpose: This function contains the main loop for the screen displaying the Enigma Machine. It checks for button presses 
and performs the necessary actions based on which button is pressed.
"""
def main(the_plugboard):
    rotors_set = False
    the_reflector = None
    pygame.display.set_caption("The Enigma Machine")
    setup_buttons()
    set_lights()
    gray_info_btn()
    run_main = True
    offsets = None
    report_reset = False
    while run_main:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                check = False
                for btn in buttons.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != None:
                        letter = temp
                        check = True
                for btn in setting_button_icon.sprites():
                    temp = btn.on_click()
                    if temp:
                        rotors_set, the_reflector, report_reset = settings(rotors_set, the_reflector, report_reset)
                if check and rotors_set:
                    if the_plugboard == None:
                        the_plugboard = Plugboard(plugboard_settings)
                    the_enigma_machine = EnigmaMachine(rotors_, the_reflector, the_plugboard)
                    result = the_enigma_machine.encrypting(letter)
                    offsets = the_enigma_machine.current_offsets
                    fast, middle, left = offsets
                    for btn in lights_button.sprites():
                        btn.change_background(result, lights_on)
                btn = grey_info_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        info_page("Wirings")
        window()
        if offsets != None:
            the_offsets = [left, middle, fast]
            the_letters = []
            for offset in the_offsets:
                the_letters.append(chr(offset + 65))
            for num in range(3):
                text0 = font.render(the_letters[num], True, "white")
                WINDOW.blit(text0, ((60 * num * 1.42 + 237), 80))
        if report_reset:
            main(the_plugboard)
        buttons.update()
        setting_button_icon.update()
        lights_button.update()
        grey_info_button.update()
        grey_info_button.draw(WINDOW)
        buttons.draw(WINDOW)
        setting_button_icon.draw(WINDOW)
        lights_button.draw(WINDOW)
        pygame.display.flip()

"""
Name: settings
Parameters: None
Returns: rotors_set: Boolean, the_reflector: Object, report_reset: Boolean
Purpose: This function has the loop for the settings page, it displays the buttons that will let user either set rotors
and plugboard, or allow them to return the menu. It also has an information button, and exit button. The function checks
inputs from each button, and performs the necessary actions based on which button is pressed. It also reports the main
loop in an event of reset so necessary actions can be taken.
"""
def settings(rotors_set, the_reflector, report_reset):
    from main_menu import mainMenu, button_bg_
    pygame.display.set_caption("Settings")
    settings_buttons(button_bg_)
    set_info()
    close_page()
    run_settings = True
    while run_settings:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                run_settings = close_the_page("The Enigma Machine")
                for btn in setting_button.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != None:
                        if temp == "Return Menu":
                            mainMenu()
                        if temp == "Set Plugboard":
                            set_plugboard()
                        elif temp == "Set Rotors":
                            checker = False
                            while not checker:
                                returned = set_rotors()
                                if returned != None:
                                    first, second, third = returned
                                    rotors_set = first
                                    the_reflector = second
                                    reset = third
                                    if not reset:
                                        checker = True
                                    else:
                                        report_reset = True
                                else:
                                    checker = True
                btn = info_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        info_page("Settings")

        WINDOW.fill("#abd1ed")
        setting_button.update()
        close_button.update()
        info_button.update()
        info_button.draw(WINDOW)
        close_button.draw(WINDOW)
        setting_button.draw(WINDOW)
        pygame.display.flip()

    return rotors_set, the_reflector, report_reset

"""
Name: set_rotors
Parameters: None
Returns: rotors_set: Boolean, the_reflector: Object
Purpose: This function displays the screen that lets user pick rotor settings. It checks for inputs from the buttons, 
and performs the necessary actions based on which button is pressed. Additionally, it checks the validity of the inputs 
and handles cases where the user selects more than necessary. It also allows the user to reset settings if they wish.
The function instantiates the rotors and the reflector by using the settings provided by the user through the GUI.
It also shows the user selected settings on the screen once they're selected.
"""
def set_rotors():
    pygame.display.set_caption("Set Rotors")
    rotor_position_buttons = pygame.sprite.Group()
    rotor_name_buttons = pygame.sprite.Group()
    reset_button = pygame.sprite.Group()
    plugboard_buttons(rotor_position_buttons, reset_button, 350)
    rotor_names(rotor_name_buttons)
    reflector_options()
    set_info()
    close_page()
    selection_buttons = pygame.sprite.Group()
    twoitemselection = []
    rotorselection = []
    selectedreflector = []
    selection_data = []
    run_set_rotors = True
    condition = False
    reopen = False
    check = 1
    while run_set_rotors:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                run_set_rotors = close_the_page("Settings")
                for btn in reflectors.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != None:
                        if temp not in selectedreflector:
                            selectedreflector.append(temp)
                        condition = True
                if condition:
                    reflectors.empty()
                for btn in rotor_name_buttons.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != None:
                        if len(rotorselection) < 1:
                            rotorselection.append(temp)
                        else:
                            rotorselection = []
                            rotorselection.append(temp)
                for btn in range(len(rotor_position_buttons.sprites())):
                    letter = rotor_position_buttons.sprites()[btn].on_click_keyboard()
                    if letter != None:
                        if len(twoitemselection) < 2:
                            twoitemselection.append(letter)
                        else:
                            twoitemselection = []
                            twoitemselection.append(letter)
                button = reset_button.sprites()[0]
                temp = button.on_click_keyboard()
                if temp == "Reset":
                    reopen = True
                    run_set_rotors = False
                if len(rotorselection) == 1 and len(twoitemselection) == 2 and check < 4:
                    letter, notch = twoitemselection
                    selection_buttons_setRotors(rotorselection[0], letter, notch, selection_buttons, int(check))
                    templist = []
                    templist.append(rotorselection[0]) ; templist.append(letter) ; templist.append(notch)
                    selection_data.append(templist)
                    check += 1
                    rotorselection = []
                    twoitemselection = []
                if len(selection_data) == 3 and len(selectedreflector) == 1:
                    options = [I, II, III, IV, V]
                    str_options = ["I", "II", "III", "IV", "V"]
                    if selectedreflector[0] == "A":
                        the_reflector = Reflector(Reflector_A)
                    elif selectedreflector[0] == "B":
                        the_reflector = Reflector(Reflector_B)
                    elif selectedreflector[0] == "C":
                        the_reflector = Reflector(Reflector_C)
                    for x in range(3):
                        rotorNo, letter, notch = selection_data[x]
                        wiring = None
                        for i in range(5):
                            if rotorNo == str_options[i]:
                                wiring = options[i]
                        offset = ord(letter) - ord("A")
                        rotors_[2 - x] = Rotor(rotorNo, wiring, letter, offset, notch)
                    rotors_set = True
                btn = info_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        info_page("Set Rotors")


        WINDOW.fill("#abd1ed")
        text0 = font.render("Selection", True, "white")
        WINDOW.blit(text0, (335, 25))
        text0 = font.render("Reflector", True, "white")
        WINDOW.blit(text0, (617, 25))
        if condition:
            refl = font.render(str(selectedreflector[0]), True, "white")
            WINDOW.blit(refl, (675, 70))
        order = ["3 Left","2 Middle","1 Fast"]
        for num in range(len(order)):
            text01 = font.render(order[num], True, "white")
            WINDOW.blit(text01,(150*num*1.1 + 175, 75))
        texts = ["Rotors", "Letter", "Notch"]
        for each in range(len(texts)):
            text1 = font.render(texts[each], True, "white")
            WINDOW.blit(text1, (50, (50 * each + 110)))



        rotor_position_buttons.update()
        reset_button.update()
        rotor_name_buttons.update()
        info_button.update()
        close_button.update()
        selection_buttons.update()
        reflectors.update()
        reflectors.draw(WINDOW)
        selection_buttons.draw(WINDOW)
        close_button.draw(WINDOW)
        info_button.draw(WINDOW)
        rotor_name_buttons.draw(WINDOW)
        rotor_position_buttons.draw(WINDOW)
        reset_button.draw(WINDOW)
        pygame.display.flip()

    if reopen:
        rotors_set = False
        the_reflector = None
        ifreset = True
        return rotors_set, the_reflector, ifreset
    if len(selection_data) == 3 and len(selectedreflector) == 1:
        ifreset = False
        return rotors_set, the_reflector, ifreset



"""
Name: set_plugboard
Parameters: None
Returns: None
Purpose: This function allows the user to select two letters and "add a plug" between them. The user basically selects
two letters to connect to each other, so they can be swapped upon input in Plugboard. The user needs to select letters
from the keyboard on screen, since each letter can only be selected once, the letter/button user has selected will 
disappear. When the user selects two letters, both of them will be shown on screen to show user the selected letters.
There is also a reset button that the user can use to reset selected letters.
"""
def set_plugboard():
    plugs = []
    twoitemlist = []
    pair_font = load_font(33)
    pygame.display.set_caption("Set Plugboard")
    plugboard_button = pygame.sprite.Group()
    reset_button = pygame.sprite.Group()
    set_info()
    close_page()
    plugboard_buttons(plugboard_button, reset_button, 350)
    run_set_plugboard = True
    while run_set_plugboard:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for btn in plugboard_button.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != None:
                        letter = temp
                        if len(twoitemlist) < 2:
                            twoitemlist.append(letter)
                        else:
                            twoitemlist = []
                            twoitemlist.append(letter)
                        if twoitemlist not in plugs:
                            plugs.append(twoitemlist)
                        btn.remove_button()
                for button in reset_button.sprites():
                    temp = button.on_click_keyboard()
                    if temp == "Reset":
                        set_plugboard()
                run_set_plugboard = close_the_page("Settings")
                btn = info_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        info_page("Set Plugboard")


        WINDOW.fill("#abd1ed")
        text0 = font.render("Selection", True, "white")
        WINDOW.blit(text0, (337, 60))
        if plugs != []:
            for items in range(len(plugs)):
                if len(plugs[items]) == 2:
                    first, second = plugs[items]
                    text = pair_font.render(f"{first} and {second}", True, "white")
                    if items < 6:
                        WINDOW.blit(text, (items * 115 + 50, 115))
                    elif items < 12:
                        WINDOW.blit(text, ((items - 6) * 115 + 50, 150))
                    else:
                        WINDOW.blit(text, ((items - 12) * 115 + 50, 185))
                    temp1 = ord(first) - ord("A")
                    plugboard_settings[temp1] = second
                    temp2 = ord(second) - ord("A")
                    plugboard_settings[temp2] = first

        plugboard_button.update()
        plugboard_button.draw(WINDOW)
        reset_button.update()
        reset_button.draw(WINDOW)
        info_button.update()
        info_button.draw(WINDOW)
        close_button.update()
        close_button.draw(WINDOW)
        pygame.display.flip()


if __name__ == "__main__":
    main(None)