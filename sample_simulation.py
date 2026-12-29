from shared_constants import *
from GUI_constants import *
with_reflector = pygame.image.load(os.path.join("assets", "simulation_with_reflector.jpg"))

"""
Name: simulation_window
Parameters: None
Returns: None
Purpose: This function sets the background to the sample simulation photo that includes the figures of rotors and the
reflector.
"""
def simulation_window():
    WINDOW.blit(with_reflector, (0, 0))

"""
Name: selected_rotors_btns
Parameters: None
Returns: None
Purpose: This function creates the buttons for the user inputs, these buttons also light up when a letter is returned 
from the rotors to indicate the outcome.
"""
def selected_rotors_btns():
    i = 1
    options = ["A", "B", "C"]
    font = load_font(31)
    for num in range(len(options)):
        btn = Button(50, 50, 725, 300 + ((int(num)-1)*50*1.1), button_background, (50, 50), options[num],font, (17, 15), "black", "red", "blue")
        sim_letter_options.add(btn)
        i += 1

"""
Name: draw_the_line
Parameters: colour: string, start: tuple, end: tuple
Returns: None
Purpose: This function draws the lines between rotor figures, they mimic the cables that connect rotors in the 
real Enigma Machine.
"""
def draw_the_line(colour, start, end):
    pygame.draw.line(WINDOW, colour, start, end, 3)

"""
Name: sample_sim
Parameters: None
Returns: None
Purpose: This function contains the main loop for the sample simulation. It checks user inputs, performs the necessary 
actions based on them, and provides feedback through GUI when required. For example, if the user presses one of the
input letters, it shows them the path of encryption on the cables with red, and the return path with blue. It also
lights up the letter it returns by lighting up that letter for a few seconds. It also has an information button that
explains what cables and colours mean to the user, as well as an exit button that returns the user to the main menu.
"""
def sample_sim():
    runmain = True
    pygame.display.set_caption("Sample Simulation")
    selected_rotors_btns()
    close_page()
    set_info()
    while runmain:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for btn in sim_letter_options.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != []:
                        if temp == "A":
                            pressed_A = True
                        elif temp == "B":
                            pressed_B = True
                        elif temp == "C":
                            pressed_C = True
                btn = info_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        info_page("Sample Simulation")
                btn = close_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        runmain = close_the_page("Main Menu")
            else:
                pressed_A = False
                pressed_B = False
                pressed_C = False
            simulation_window()
            returned_A = highlight_pathway_A(pressed_A, False)
            returned_B = highlight_pathway_B(pressed_B, False)
            returned_C = highlight_pathway_C(pressed_C, False)
            if returned_A:
                highlight_pathway_C(pressed_C, returned_A)
                for btn in sim_letter_options.sprites():
                    btn.change_background("C", lights_on)
            elif returned_B:
                highlight_pathway_A(pressed_A, returned_B)
                for btn in sim_letter_options.sprites():
                    btn.change_background("A", lights_on)
            elif returned_C:
                highlight_pathway_B(pressed_B, returned_C)
                for btn in sim_letter_options.sprites():
                    btn.change_background("B", lights_on)
            info_button.update()
            sim_letter_options.update()
            close_button.update()
            close_button.draw(WINDOW)
            sim_letter_options.draw(WINDOW)
            info_button.draw(WINDOW)
            pygame.display.flip()

"""
Name: highlight_pathway_A
Parameters: pressed_A: Boolean, returned: Boolean
Returns: Boolean
Purpose: This function draws the lines for the pathway of input letter A. It also lights up red if user presses A.
It is also used to highlight the return path for the input letter C, in this case it lights up as blue. Otherwise, it
stays white to indicate cables between rotors.
"""
def highlight_pathway_A(pressed_A, returned):
    check = False
    if returned:
        colour = "blue"
    elif pressed_A:
        colour = "red"
        check = True
    else:
       colour = "white"
    draw_the_line(colour, (499, 337), (605, 254))
    draw_the_line(colour, (292, 388),(382, 337))
    draw_the_line(colour, (81, 256), (178, 410))
    return check

"""
Name: highlight_pathway_B
Parameters: pressed_A: Boolean, returned: Boolean
Returns: Boolean
Purpose: This function draws the lines for the pathway of input letter B. It also lights up red if user presses A.
It is also used to highlight the return path for the input letter A, in this case it lights up as blue. Otherwise, it
stays white to indicate cables between rotors.
"""
def highlight_pathway_B(pressed_B, returned):
    check = False
    if returned:
        colour = "blue"
    elif pressed_B:
        colour = "red"
        check = True
    else:
        colour = "white"
    draw_the_line(colour, (497, 283), (605, 340))
    draw_the_line(colour, (292, 345), (379, 275))
    draw_the_line(colour, (81, 340), (178, 340))
    return check

"""
Name: highlight_pathway_C
Parameters: pressed_A: Boolean, returned: Boolean
Returns: Boolean
Purpose: This function draws the lines for the pathway of input letter C. It also lights up red if user presses A.
It is also used to highlight the return path for the input letter B, in this case it lights up as blue. Otherwise, it
stays white to indicate cables between rotors.
"""
def highlight_pathway_C(pressed_C, returned):
    check = False
    if returned:
        colour = "blue"
    elif pressed_C:
        colour = "red"
        check = True
    else:
        colour = "white"
    draw_the_line(colour, (498, 382), (605, 382))
    draw_the_line(colour, (291, 293), (382, 382))
    draw_the_line(colour, (81, 422), (176, 262))
    return check


if __name__ == "__main__":
    sample_sim()