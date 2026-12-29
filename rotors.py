from rotor_constants import *

"""
Name: Rotor
Purpose: This class creates each rotor. Rotors are crucial components of the Enigma Machine, they 
scramble the letters.
"""
class Rotor:
    """
    Name: __init__
    Parameters: rotorNo: string, wiring: list, letter: string, offset: integer, notch: string
    Returns: None
    Purpose: Constructor to set the Rotors that are later going to be used in the encryption/decryption
    process.
    """
    def __init__(self, rotorNo, wiring, letter, offset, notch):
        self.__rotorNumber = rotorNo
        self.__initialPosition = letter
        self.__rotorWiring = wiring
        self.__notch = notch
        self.__offset = offset

    """
    Name: step
    Parameters: None
    Returns: None
    Purpose: This method steps the rotor.
    """
    def step(self):
        self.__offset = (self.__offset + 1) % 26


    """
    Name: checkNotch
    Parameters: None
    Returns: Boolean
    Purpose: This method checks if the rotor is at its notch and returns true if it is, false otherwise.
    """
    def checkNotch(self):
        if self.__offset == (ord(self.__notch) - ord("A")):
            return True
        else:
            return False

    """
    Name: forwardScrambling
    Parameters: letter: integer
    Returns: integer
    Purpose: This method implements the forward scrambling while using modular arithmetics to wrap 
    around letters. When a letter input comes in effective index is found by adding the offset (the 
    position of the top letter on the rotor in the alphabet) to input letters position and then using
    mod 26 we make sure that the effective index does not end up being a number that does not convert
    to a letter. Essentially, this wraps up the end of the wiring list to the beginning, like a circular
    queue. Then it finds the letter that matches that effective index position in the list using the wiring
    list. This is the result of a single rotors forward scrambling process. We do this 3 times in total,
    however, that is done by the machine class itself rather than it the rotor class. As a rotor is an object,
    but the machine itself does the encryption process by handling each rotor. Finally, it returns encoded
    letter (int) - offset (int). This is the number that is returned, as this would remove the added offset 
    before, during the scrambling process, removing the first rotors influence so when it returns the output number
    it can be used by the other rotors.
    
    """
    def forwardScrambling(self, letter):
        effective_index = (letter + self.__offset) % 26
        encoded_letter = self.__rotorWiring[effective_index]
        return (encoded_letter - self.__offset) % 26

    """
    Name: _backwardsScrambling
    Parameters: letter: integer
    Returns: integer
    Purpose: This method implements the backward scrambling process that is done a bit differently from the forward 
    scrambling, hence I have decided to make another method for it. Backward scrambling is done by firstly adding the 
    input offset to the input letter and applying mod 26 to the result number. This is , again, for wrapping up the 
    letters so it does not end up being a greater number that would not have a match within the alphabet. I have used 
    modular arithmetics to do this rather than manipulating arrays, as I found this method more efficient. 
    
    The difference of the backward scrambling is that, rather than using the effective index to find a letter within the 
    wiring: it does it with a method that is literally the opposite. It takes in the input letter, finds its position 
    within the wiring, and finally it uses that position to return the letter that would match that position within the 
    English alphabet. 
    
    This is basically what I have done this function, findLetter is a method that essentially finds the position of the 
    paramater within the rotors wiring.
    """
    def backwardsScrambling(self, letter):
        input_index = (letter + self.__offset) % 26
        result = self.__findLetter(self.__rotorWiring, chr(input_index + ord("A")))
        return (result - self.__offset) % 26

    """
    Name: resetRotors
    Parameters: None
    Returns: None
    Purpose: This method is used to reset the rotor settings.
    """
    def resetRotors(self):
        self.__offset = (ord(self.__initialPosition) - ord("A"))


    """
    Name: the_offset
    Parameters: None
    Returns: integer
    Purpose: This method is a getter for the offset of the rotor. 
    """
    @property
    def the_offset(self):
        return self.__offset

    """
    Name: __findLetter
    Parameters: wiring: list, searchingFor: string
    Returns: integer
    Purpose: This is a static method that helps to find the position of the searched letter , from the wiring, in the 
    alphabet.
    """
    @staticmethod
    def __findLetter(wiring, searchingFor):
        for letter in range(26):
            if chr(wiring[letter] + 65) == searchingFor:
                return letter


"""
Name: Reflector
Purpose: This class creates the reflector of the Enigma Machine
"""
class Reflector:
    """
    Name: __init__
    Parameters: wiring: list
    Returns: None
    Purpose: Constructor that initialises the wiring attribute of the Reflector class.
    """
    def __init__(self, wiring):
        self.__wiring = wiring

    """
    Name: reflect
    Parameter: position: integer
    Returns: integer
    Purpose: This method reflects the input letter using the Reflectors wiring.
    """
    def reflect(self, position):
        return self.__wiring[position]



