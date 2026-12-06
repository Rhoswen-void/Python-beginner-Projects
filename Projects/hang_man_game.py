#Hangman game in python
import random

#A fixed list of words stored as a tuple. Making them immutable and preventing any accidental changes
words = (
    # Fruits & Food
    "apple", "orange", "banana", "coconut", "pineapple", "strawberry", 
    "blueberry", "watermelon", "avocado", "pomegranate", "pancake", 
    "spaghetti", "chocolate", "sandwich", "croissant",

    # Animals
    "elephant", "giraffe", "kangaroo", "chameleon", "flamingo", 
    "octopus", "cheetah", "hedgehog", "alligator", "penguin", 
    "platypus", "dolphin", "rhinoceros", "chimpanzee", "hippopotamus",

    # Tech & Science
    "python", "computer", "algorithm", "keyboard", "database", 
    "software", "hardware", "internet", "dinosaur", "telescope", 
    "microscope", "laboratory", "molecule", "astronomy", "velocity",

    # Places & Nature
    "mountain", "waterfall", "volcano", "glacier", "blizzard", 
    "rainforest", "canyon", "archipelago", "desolation", "horizon", 
    "continent", "wilderness", "monument", "lighthouse", "sanctuary",

    # Objects & Everyday Things
    "umbrella", "backpack", "binoculars", "headphones", "telescope", 
    "chandelier", "sundial", "hourglass", "kaleidoscope", "compass",

    # Verbs & Adjectives (Trickier guesses)
    "mysterious", "whimsical", "adventure", "puzzle", "labyrinth", 
    "symphony", "whisper", "avalanche", "phantom", "paradox", 
    "quicksand", "vortex", "blizzard", "treacherous", "serendipity",
)

#A dictionary to store the hangman ascii art for each stage of the game. The keys represent the number of letters guessed wrongly.
hangman_art = { 
    0: (
        "  +---+",
        "  |   |",
        "      |",
        "      |",
        "      |",
        "      |",
        "=========",
    ),
    1: (
        "  +---+",
        "  |   |",
        "  O   |",
        "      |",
        "      |",
        "      |",
        "=========",
    ),
    2: (
        "  +---+",
        "  |   |",
        "  O   |",
        "  |   |",
        "      |",
        "      |",
        "=========",
    ),
    3: (
        "  +---+",
        "  |   |",
        "  O   |",
        " /|   |",
        "      |",
        "      |",
        "=========",
    ),
    4: (
        "  +---+",
        "  |   |",
        "  O   |",
        " /|\\  |",
        "      |",
        "      |",
        "=========",
    ),
    5: (
        "  +---+",
        "  |   |",
        "  O   |",
        " /|\\  |",
        " /    |",
        "      |",
        "=========",
    ),
    6: (
        "  +---+",
        "  |   |",
        "  O   |",
        " /|\\  |",
        " / \\  |",
        "      |",
        "=========",
    ),
}

#A function that displays every stage of the hangman ascii art based on the number of wrong guesses
def display_man(wrong_guesses):
    for i in hangman_art[wrong_guesses]:
        print(i)

#This basically shows how many the length of the word and how many of the letters are guessed along with their proper placement and the ones that 
#are not guessed are shown as underscores
def display_hint(hint):
    print(" ".join(hint))

#This is the end of the game and is only executed when either the total number of guesses are exhausted or
#The player has properly guessed the word.
def display_answer(answer):
    print("The word was:",answer)

#Main func that runs the game and handles the logic of the game.
def main():
    answer = random.choice(words)
    hint = ["_"]*len(answer)
    wrong_guesses = 0
    is_running = True
    flag = False

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid Input..")
            continue

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1        

        if wrong_guesses == 6:
            flag = False
            break
        elif "".join(hint) == answer:
            flag = True
            break

    display_man(wrong_guesses)
    display_hint(hint)

    if flag:
        print("You got the word!!")
    elif not flag:
        print("Sorry! you didn't get the word...")

    display_answer(answer)
        

if __name__ == "__main__":
    main()
        
