import random
import string
alphabet = list(string.ascii_uppercase)


class SubstitutionCipher:
    """
    Attributes:
        permutation (list): The permutation of the alphabet used as the key. It is a list of uppercase
            characters.
        offset (int): The ASCII value of the letter 'A'. A static utility attribute to help you calculate
            a letter's position in the alphabet from 0 (A) to 25 (Z).
    """
    offset = ord('A')

    def __init__(self, permutation: list):
        self.permutation = permutation

    def encrypt(self, plaintext: str):
        """
        Encrypts a plaintext string.
        It should:
            1. Convert lowercase input to uppercase
            2. Leave whitespace and punctuation as is

        Parameters
        ----------
        plaintext : str
            The plaintext string.

        Returns
        -------
        str
            The ciphertext string.
        """
        # get position of letter and sub with letter from permutation at that position
        ciphertext = ''
        for char in plaintext:
            if char.isalpha():
                position = ord(char.upper()) - self.offset
                ciphertext += self.permutation[position]
            else:
                ciphertext += char
        return ciphertext

    def decrypt(self, ciphertext: str):
        """
        Decrypts a ciphertext string
        It should:
            1. Convert lowercase input to uppercase
            2. Leave whitespace and punctuation as is

        Parameters
        ----------
        ciphertext : str
            The ciphertext string.

        Returns
        -------
        str
            The plaintext string.
        """
        # find position of letter in the permutation
        plaintext = ''
        for char in ciphertext:
            if char.isalpha():
                position = self.permutation.index(char.upper())
                plaintext += chr(position + self.offset)
            else:
                plaintext += char
        return plaintext
