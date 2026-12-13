alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]






go_again = 'yes'


def encryption(message, shift, direction):
    result =""
    shift = shift % len(alphabets)
    shift_amount = shift if direction == 'encode' else -shift
    for letter in message:
            if letter in alphabets:
                   result += alphabets[(alphabets.index(letter) + shift_amount)% len(alphabets)]

            elif letter not in alphabets:
                result += letter





    return result




while go_again == 'yes':
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    if direction == 'encode':
        encoded_message = encryption(text,shift, direction)
        print(f"Here's the encode result:{encoded_message}!\n")



    elif direction == 'decode':
        decoded_message = encryption(text,shift, direction)
        print(f"Here's the decrypt result:{decoded_message}!\n")

    else:
        print("Invalid Direction!")

    go_again = input("Type 'yes' if you want to go again, otherwise type 'no'.\n").lower()

