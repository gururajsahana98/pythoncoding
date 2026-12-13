import random

word_list = ["apple","banana","orange","grapes"]
chosen_word = random.choice(word_list)
print(chosen_word)
print("_" * len(chosen_word))
is_game_over = False
lives = 6
guessed_letters = []
is_letter_present = False

while not is_game_over:
    display = ""
    guess = input("Guess a letter: ")


    for letter in chosen_word:
        if letter == guess:
            guessed_letters.append(letter)
            display+=letter
        elif letter in guessed_letters:
            display+=letter
        else:
           display+= "_"
           is_letter_present = False

    if guess not in chosen_word:
        lives -= 1




    print(display)
    if "_" not in display:
        is_game_over = True
        print("You win!")

    print(lives)
    if lives == 0:
        is_game_over = True
        print("You lose!")