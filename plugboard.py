"""
Name: Plugboard
Purpose: This class is for the Plugboard which is a component of the Enigma Machine, it swaps letters
if there is a plug between them. The plugboard is used twice in a single letters encryption/decryption
process.
"""

class Plugboard:
    """
    Name: __init__
    Parameters: plugs: list
    Returns: None
    Purpose: Constructor to set the object plugboard with no plugs when it is instantiated.
    """
    def __init__(self, plugs):
        if plugs == None:
            self.__settings = [None, None, None, None, None, None, None, None, None, None, None, None,
                               None, None, None, None, None, None, None, None, None, None, None, None,
                               None, None]
        else:
            self.__settings = plugs
        self.__plugsSet = False

    """
    Name: swap
    Parameters: letter: string
    Returns: string
    Purpose: This function does the swapping that takes place in the plugboard, it checks if there is
    a plug exists for the input letter; if there is, it swaps the letter to the other one, if not it 
    returns the input letter as it is.
    """
    def swap(self, letter):
        temp0 = (ord(letter) - ord("A"))
        if self.__settings[temp0] != None:
            temp = self.__settings[temp0]
            return temp
        else:
            return letter

    """
    Name: resetPlugs
    Parameters: None
    Returns: None
    Purpose: This function allows the plugboard to reset its settings, if that's what the user wants,
    so they can set new plugs.
    """
    def resetPlugs(self):
        self.__settings = [None, None, None, None, None, None, None, None, None, None, None, None,
                           None, None, None, None, None, None, None, None, None, None, None, None,
                           None, None]

    """
    Name: setPlugs
    Parameters: None
    Returns: None
    Purpose: This function sets the plugs, it takes user input to do so. The user can't set a plug to
    the same letter if there is already plugged into another letter. The user can't pick a letter that 
    does not exist in the English alphabet, and they have to pick letters. The maximum plugs that can be
    used is 13, however the program warns the user that 10 plugs is the usual amount after 10 plugs have 
    used, and asks the user if they wish to add more plugs.
    """
    def setPlugs(self):
        if self.__plugsSet:
            answer = input("You have already set plugs, would you like to set them again?")
            if answer.lower().startswith("y"):
                self.resetPlugs()
            else:
                pass
        choice = []
        choosing = True
        check = 0
        while choosing:
            try:
                temp = input("Please enter the letter you want to add a plug to.").upper()
                temp2 = input("Please enter another letter you want to add a plug to").upper()
                if not temp.isalpha() or not temp2.isalpha():
                    raise TypeError
                if temp.upper() == temp2.upper():
                    print("Please enter letters that are different from each other!")
                    pass
                for x in range(len(choice)):
                    for y in range(2):
                        if choice != []:
                            if temp == choice[x][y]:
                                print(f"You've already added a plug to {temp}")
                                temp = input("Please enter another letter you want to add a plug to")
                            if temp2 == choice[x][y]:
                                print(f"You've already added a plug to {temp2}")
                                temp2 = input("Please enter another letter you want to add a plug to")
                tempList = [temp, temp2]
                choice.append(tempList)
                addMore = input("Would you like to add more?")
                if addMore.lower().startswith("y"):
                    if check < 13:
                        check += 1
                    else:
                        print("You can't add more plugs!")
                        choosing = False
                    if check == 10:
                        choice1 = input("You've added the usual amount of plugs, would you like to add more?")
                        if not choice1.lower().startswith("y"):
                            choosing = False
                else:
                    choosing = False
            except TypeError:
                print("Letters only please!")
            except:
                print("Invalid, please try again.")
            for term in range(len(choice)):
                letters = choice[term]
                first, second = letters
                temp1 = ord(first) - ord("A")
                self.__settings[temp1] = second
                temp2 = ord(second) - ord("A")
                self.__settings[temp2] = first
        self.__plugsSet = True

    """
    Name: the_settings
    Parameters: None
    Returns: List
    Purpose: This is just a getter function for the settings of the plugboard. So they can be viewed 
    by the user. This is necessary as I use private attributes, the settings couldn't have been shown
    by just printing them.
    """
    @property
    def the_settings(self):
        return self.__settings

if __name__ == "__main__":
    a = Plugboard()
    a.setPlugs()
    print(a.the_settings())
    print(a.swap("A"))
