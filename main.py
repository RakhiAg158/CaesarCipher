# TODO-1: Import and print the logo from art.py when the program starts.
import art
print(art.logo)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# TODO-2: What happens if the user enters a number/symbol/space?


def caesar(directions,original_text,shift_text):
    result_text=""
    if directions == "decode":
        shift_text *= (-1)
    for i in original_text:
        if i not in alphabet:
            result_text+=i
        else:
            ind = alphabet.index(i) + shift_text
            ind %= len(alphabet)
            result_text += alphabet[ind]
    print(f"Here is the {directions}d result: {result_text}")

# TODO-3: Can you figure out a way to restart the cipher program?
should_run=True
while should_run:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(direction,text,shift)
    a = input("Type 'yes' if you want to go again. Otherwise, type 'no'")
    if a == 'no':
        should_run = False
        print("Good Bye")

