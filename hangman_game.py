import random
word_list =["python","library","dimond","programming","computer"]
secret_word = random.choice(word_list)
correct_letters = []
wrong_letters =[]
max_attempts = 6
def display_current_word():
    display = ""
    for letter in secret_word:
        if letter in correct_letters:
            display += letter + ""
        else:
            display += "_"
    return display
print("======Welcome to Hangman Game!======")
while len(wrong_letters) < max_attempts:
    current_display = display_current_word()
    print("\nWord:", current_display)
    if "_" not in current_display:
        print("Congratulations! You guessed the word:", secret_word)
        break
    guess = input("Enter a single letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please print only one alphabet.")
        continue
    if guess in correct_letters or guess in wrong_letters:
        print("You already guessed that letter.")   
        continue    
    if guess in secret_word:
        correct_letters.append(guess)
        print("Correct Guesss!")
    else:
        wrong_letters.append(guess)
        remaining_attempts = max_attempts - len(wrong_letters)
        print("Wrong Guess!")
        print("Wrong Letters:", wrong_letters)
        print("Remaining Attempts:", remaining_attempts)