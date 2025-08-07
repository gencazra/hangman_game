import random
from hangman_words import word_list
from hangman_ascii import stages

lives = 6
chosen_word = random.choice(word_list)
print(chosen_word)  

word_length = len(chosen_word)
display = "_" * word_length
print("Word to guess: " + display)

game_over = False
correct_letters = []

while not game_over:
    print(f"\n**************************** {lives}/6 LIVES LEFT ****************************")
    guess = input("Guess a letter: ").lower()

    if guess in correct_letters:
        print(f"You've already guessed '{guess}'")
        continue

    if guess in chosen_word:
        correct_letters.append(guess)
        print("Correct guess!")
    else:
        lives -= 1
        print(f"You guessed '{guess}', that's not in the word. You lose a life.")
        print(stages[6 - lives])  

        if lives == 0:
            game_over = True
            print(f"*********************** IT WAS {chosen_word}! YOU LOSE ***********************")
            break

    display = ""
    for letter in chosen_word:
        if letter in correct_letters:
            display += letter
        else:
            display += "_"

    print("Word to guess: " + display)

    if "_" not in display:
        game_over = True
        print("**************************** YOU WIN ****************************")
