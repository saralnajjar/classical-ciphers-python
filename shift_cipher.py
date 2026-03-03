
class ShiftCipher:
    """
    ShiftCipher class (TO BE COMPLETED).

    Attributes:
        shift (int): The number or letters to shift forward or backward
        offset (int): The ASCII value of the letter 'A'. A static utility attribute to help you calculate
            a letter's position in the alphabet from 0 (A) to 25 (Z).
    """

    offset = ord('A')

    def __init__(self, shift: int):
        self.shift = shift

    def __shift_letter(self, letter: str, forward: bool):
        """
        TO BE COMPLETED

        Private method to shift a letter a number of positions forward or backward in the alphabet.

        Parameters
        ----------
        letter : str
            The letter to be shifted.
        forward : bool
            Whether to shift forward (True) or backward (False).

        Returns
        -------
        str
            The shifted letter.
        """
        # convert letter to position
        position = ord(letter.upper()) - self.offset

        # shift forward or backward
        if forward:
            new_position = (position + self.shift) % 26
        else:
            new_position = (position - self.shift) % 26

        # convert back to letter 
        shifted_letter = chr(new_position + self.offset)
        return shifted_letter

    def encrypt(self, plaintext: str):
        """
        TO BE COMPLETED

        Encrypts a plaintext string.
        It should:
            1. Convert lowercase input to uppercase
            2. Leave whitespace and punctuation as is
            3. Use self.__shift_letter to encrypt an individual letter

        Parameters
        ----------
        plaintext : str
            The plaintext string.

        Returns
        -------
        str
            The ciphertext string.
        """
        ciphertext = ''
        for char in plaintext:
            if char.isalpha():
                ciphertext += self.__shift_letter(char, forward=True)
            else:
                ciphertext += char
        return ciphertext

    def decrypt(self, ciphertext: str):
        """
        TO BE COMPLETED

        Decrypts a ciphertext string
        It should:
            1. Convert lowercase input to uppercase
            2. Leave whitespace and punctuation as is
            3. Use self.__shift_letter to decrypt an individual letter

        Parameters
        ----------
        ciphertext : str
            The ciphertext string.

        Returns
        -------
        str
            The plaintext string.
        """
        plaintext = ''
        for char in ciphertext:
            if char.isalpha():
                plaintext += self.__shift_letter(char, forward=False)
            else:
                plaintext += char
        return plaintext