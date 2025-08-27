import random
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print("You have ? chances to guess the correct number.")


def play():
    rand = random.randint(1,100)
    while True:
            print("\nSelect the difficulty level:")
            print("1. HARD (3 chances)")
            print("2. MEDIUM (6 chances)")
            print("3. EASY (9 chances)")
        
            try:
                choice = int(input("Enter your choice (1-3): "))
                if choice in [1, 2, 3]:
                    b = choice * 3  # 3, 6, or 9 chances
                    print(f"\nYou have {b} chances to guess the correct number.")
                    break
                else:
                    print("ERROR: Please choose 1, 2, or 3")
            except ValueError:
                print("ERROR: Please enter a number")

    i = 1
    B = 0
    B = b

    for i in range(B):
        n = int(input("Enter your guess: "))
        if n == rand:
            print("Congrats, You guessed right!")
            break
        elif n < rand:
            print("Sorry, you guessed lower!\n"
                  f"remaining chance: {b-1}")
            b -= 1
        else:

            print("Sorry, you guessed higher!\n"
                f"remaining chance: {b-1}")
            b -= 1
        if b == 0:                                     
            print("Game over!\n"                           
                  "Do you want to play again?")            
            nope = input("Press enter to continue...")     
            play()                                         
            if nope == "":                                 
                play()                                     

play()