from shift_cipher import ShiftCipher
from substitution_cipher import SubstitutionCipher
from vigenere_cipher import VigenereCipher
import random
import string

def main():
    print("=== Classical Cipher Tool ===\n")
    print("Choose a cipher:")
    print("1. Shift (Caesar)")
    print("2. Substitution")
    print("3. Vigenere")

    choice = input("\nEnter 1, 2 or 3: ").strip()
    action = input("Encrypt or Decrypt? (e/d): ").strip().lower()
    text = input("Enter text: ").strip()

    if choice == '1':
        shift = int(input("Enter shift value: ").strip())
        cipher = ShiftCipher(shift)
    elif choice == '2':
        alphabet = list(string.ascii_uppercase)
        random.shuffle(alphabet)
        print(f"Using random permutation key: {''.join(alphabet)}")
        cipher = SubstitutionCipher(alphabet)
    elif choice == '3':
        keyword = input("Enter keyword: ").strip()
        cipher = VigenereCipher(keyword)
    else:
        print("Invalid choice.")
        return

    if action == 'e':
        result = cipher.encrypt(text)
        print(f"\nEncrypted: {result}")
    elif action == 'd':
        result = cipher.decrypt(text)
        print(f"\nDecrypted: {result}")
    else:
        print("Invalid action.")

if __name__ == "__main__":
    main()