from rotors import *
from plugboard import *


"""
Name: EngimaMachine
Purpose: This class is to create the Enigma Machine that will handle all operations that the actual Enigma Machine does.
It has the components of the Enigma Machine as its attributes, and it uses these attributes to carry out the encryption/ 
decryption by taking in the input letter, sending it to the plugboard to swap, returning the result from plugboard to
the rotors, passing it through and back from the rotors and reflector, taking the result from the rotors & reflector to 
the plugboard, and finally returning the result of encryption/decryption.
"""
class EnigmaMachine:
    """
    Name: __init__
    Parameters: rotors: list, theReflector: object, thePlugboard: object
    Returns: None
    Purpose: Constructor to set the EnigmaMachine with specified rotors, reflector, and plugboard components.
    """
    def __init__(self, rotors, theReflector, thePlugboard):
        self.__rotors = rotors
        self.__reflector = theReflector
        self.__plugboard = thePlugboard


    """
    Name: __stepRotors
    Parameters: None
    Returns: None
    Purpose: This method is called once before each encryption process (right after a letter is input, either from 
    the keyboard or from an input word). It steps the fast rotor, as the fast rotor always steps whenever a letter 
    is input. Then, it checks if other rotors need to step as well. The function also accounts for double-stepping, 
    which is a crucial part of the encryption process, and calls the step function for each rotor that either reaches 
    its notch or needs to step
    """
    def __stepRotors(self):
        fast_at_notch = self.__rotors[0].checkNotch()
        middle_at_notch = self.__rotors[1].checkNotch()
        self.__rotors[0].step()
        if fast_at_notch or middle_at_notch:
            self.__rotors[1].step()
        if middle_at_notch:
            self.__rotors[2].step()



    """
    Name: __encodingLetter
    Parameters: letter: string
    Returns: string
    Purpose: This method carries out forward encoding, reflector, and backwards encoding. During the encryption
    process, when a letter arrives at the rotors, it is inputted from the fast rotor. It gets scrambled through fast
    rotor, middle rotor, and lastly the left rotor, after this it is reflected from the reflector, then it goes through
    (in order) left rotor, middle rotor, fast rotor. Therefore, it gets scrambled backwards. This function carries out
    this process of the Enigma Machine's rotors.
    """
    def __encodingLetter(self, letter):
        self.__stepRotors()
        letter = ord(letter) - ord("A")
        for rotor in self.__rotors:
            letter = rotor.forwardScrambling(letter)
        letter = self.__reflector.reflect(letter)
        for rotor in reversed(self.__rotors):
            letter = rotor.backwardsScrambling(letter)
        result = chr(letter + ord("A"))
        return result


    """
    Name: __resetRotor
    Parameters: None
    Returns: None
    Purpose: This method resets the rotors to their initial position.
    """
    def __resetRotor(self):
        for rotor in self.__rotors:
            rotor.resetRotors()

    """
    Name:current_offsets
    Parameters: None
    Returns: list
    Purpose: This is a getter method for the offsets of the rotors. This method returns 3 of the offsets so they can 
    be shown on the GUI as letters and the user can see them.
    """
    @property
    def current_offsets(self):
        temp_list = []
        for rotor in self.__rotors:
            temp_list.append(rotor.the_offset)
        return temp_list

    """
    Name: encryptingword
    Parameters: word: string
    Returns: list
    Purpose: This method is used to encrypt or decrypt whole words rather than having each letter inputted one by one.
    """
    def encryptingword(self, word):
        templist = []
        for x in word:
            result = self.encrypting(x)
            templist.append(result)
        return templist


    """
    Name: encrypting
    Parameters: keyboardInput: string
    Returns: string
    Purpose: This method gets the input letter from keyboard, and passes it through (in order) plugboard, rotors, and
    plugboard again. Then it returns the result of the encryption.      
    """
    def encrypting(self, keyboardInput):
        plugboard_result = self.__plugboard.swap(keyboardInput)
        encoding_result = self.__encodingLetter(plugboard_result)
        return self.__plugboard.swap(encoding_result)

"""
Name: choice
Parameter: None
Returns rotors_: list
Purpose: This function allows user to select text based settings for the rotors. 
"""
def choice():
    selectedRotors = []
    initialLetters = []
    choicesWiring = []
    three = 3
    options = [I, II, III, IV, V]
    str_options = ["I", "II", "III", "IV", "V"]# here you are allowing the user to pick the same rotor
    for num in range(three):                      # although this might be a good feature this was not the case
        asking = True                       # in ww2, so maybe make two options available to the user
        while asking:
            try:
                print(str_options)
                select = input("Please pick a rotor.").upper()
                if select not in str_options:
                    print("That's not an option!")
                else:
                    if select in selectedRotors:
                        print("You've already selected this rotor, you can select it again if you want to but the original Enigma machines did not have duplicate rotors.")
                        choice0 = input("Would you still like to add it?")
                        if not choice0.lower().startswith("y"):
                            three += 1
                            pass
                    else:
                        asking = False
            except TypeError:
                print("Only letters please!")
            except:
                print("Invalid, please try again.")
        selectedRotors.append(select)
        result = findPos(select, str_options)
        choicesWiring.append(options[result])
    for x in range(3):
        checking = True
        while checking:
            try:
                choice1 = input(f"Please enter the first letter for the rotor {selectedRotors[x]}.").upper()
                if choice1 not in alphabet:
                    print("That's not in the English alphabet, please try again.")
                else:
                    checking = False
            except:
                print("Invalid, please try again.")
        initialLetters.append(choice1)

    rotor1 = None
    rotor2 = None
    rotor3 = None
    rotors_ = [rotor1, rotor2, rotor3]
    nothces = {"I": "Q", "II": "E", "III": "V", "IV": "J", "V": "Z"}
    for number in range(3):
        rotors_[number] = Rotor(str(selectedRotors[number]), choicesWiring[number], initialLetters[number],
                                (ord(initialLetters[number]) - ord("A")), nothces[str(selectedRotors[number])])
    return rotors_

"""
Name: findPos
Parameters: letter: str, option_str: list
Returns: rotor: integer
Purpose: This function returns the position of the selected rotor in the list options_str so the wiring of that rotor
can be found using the returned integer and the list "options".
"""
def findPos(letter, opitons_str):
    for rotor in range(5):
        if letter == opitons_str[rotor]:
            return rotor

if __name__ == "__main__":
    choice()
