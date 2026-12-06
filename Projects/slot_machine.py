#Python slot machine game
import random
#This the function that selects any 3 random symbols from the list of symbols and returns them as a list.
def spin_row():
    symbols = ["🍒", "🍋", "🍊", "🍉", "🍇"]

    results =[random.choice(symbols) for i in range(3)]
    
    return results

#This function used to print the row of symbols in a formatted way.
def print_row(row):
    #This joines the list of elements in the row with "|" as a separator
    print(" | ".join(row))

#This function is responsible for calculating and checking the payout based on the symbols in the row list
def pay_out(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍒":
            return bet * 10
        elif row[0] == "🍋":
            return bet * 5
        elif row[0] == "🍊":
            return bet * 4
        elif row[0] == "🍉":
            return bet * 3
        elif row[0] == "🍇":
            return bet * 2
        
    else:
        print("Sorry, you lost the bet..")
        return 0
    
#This main function is responsible for running the game in a loop until the player decides to quit.
def main():
    balance = 100
    #Menu
    print("***** Welcome to the Slot Machine Game *****")
    print("Symbols: 🍒 🍋 🍊 🍉 🍇")
    print("------------------------------------------------")

    while balance > 0:
        #this block of code is responsible for getting the bet amount from the user and validating it.
        bet = input(f"Enter the amount of money you want to bet (Current balance: ${balance}): ")
        if not bet.isdigit():
            print("Please enter a valid number.")
            continue

        bet = int(bet)
        if bet > balance:
            print("Insufficient balance. Please enter a valid bet amount.")
            continue
        elif bet <= 0:
            print("The bet amount must be greater than zero.")
            continue

        balance -= bet
        row = spin_row()
        print_row(row)
        balance += pay_out(row, bet)

        print(f"Do you want to play again? (y/n):")
        choice = input().lower()
        if choice == 'n':
            print(f"Thank you for playing! Your final balance is: ${balance}")
            break
        elif choice == 'y':
            continue
        else:
            print("Invalid choice. Exiting the game.")
            break

#This is the entry point of the program. It checks if the script is being run directly (not imported as a module)
if __name__ == "__main__":
    main()