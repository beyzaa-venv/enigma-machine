from shared_constants import *

"""
Name: arrangeButtons
Parameters: None
Returns: None
Purpose: This function instantiates the menu buttons for main menu.
"""
def arrangeButtons():
    names = ["Traditional", "Simulation", "Quit"]
    for i in range(3):
        btn = Button(200, 130 , 265 , 110 + (125 * i * 1.35), button_bg_ , (280, 125) , names[i], font, (45 ,55), "white", "red", "blue")
        buttons2.add(btn)

"""
Name: traditional
Parameters: None
Returns: None
Purpose: This function calls 'main()' ,from python file main_screen, when it is called.
"""
def traditional():
    from enigma_machine_GUI import main
    main(None)

"""
Name: simulation
Parameters: None
Returns: None
Purpose: This function calls 'sample_sim()' ,from python file simulation, when it is called.
"""
def simulation():
    from sample_simulation import sample_sim
    sample_sim()

"""
Name: mainMenu
Parameters: None
Returns: None
Purpose: This function has the pygame loop for the main menu, it checks for the inputs coming from the buttons that
menu has. Such as the menu buttons called "Traditional", "Simulation" and "Quit", or information button. It also updates buttons and
screen depending on button inputs.
"""
def mainMenu():
    runmain = True
    pygame.display.set_caption("Menu")
    set_info()
    arrangeButtons()
    while runmain:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for btn in buttons2.sprites():
                    temp = btn.on_click_keyboard()
                    if temp != None:
                        if temp == "Quit":
                            pygame.quit()
                            sys.exit()
                        elif temp == "Simulation":
                            simulation()
                        elif temp == "Traditional":
                            traditional()
                btn = info_button.sprites()[0]
                temp = btn.on_click()
                if temp != None:
                    if temp:
                        info_page("Menu")
        window()
        buttons2.update()
        info_button.update()
        info_button.draw(WINDOW)
        buttons2.draw(WINDOW)
        pygame.display.flip()

if __name__ == "__main__":
    mainMenu()