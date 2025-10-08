import random as ran

def Game():
    while True:
        print("What do you want to do?")
        print("1 = Guessing Game ")
        print("2 = Calculator ")
        print("3 = Exit ")
        choice = input("Enter your choice (1/2/3): ")
        if choice == '1':
            GuessingGame()
        elif choice == '2':
            Calculator()
        elif choice == '3':
            print("Exiting the program")
            break
        else:
            print("Invalid choice Please try again.")

def GuessingGame():
    try:
        while True:
            numbertoguess = ran.randint(1, 10)
            attempts = 0
            print("Welcome to the Guessing Game")
            print("I have selected a number between 1 and 10 Can you guess it")
            while True:
                guess = int(input("Enter your guess: "))
                attempts += 1
                if guess < numbertoguess:
                    print("Too low! Try again.")
                elif guess > numbertoguess:
                    print("Too high! Try again.")
                else:
                    print(f"Congratulations! You've guessed the number {numbertoguess} in {attempts} attempts.")
                    break

            again = input("Do you want to play again or exit? y = play again / n = exit: ").lower()
            if again != 'y':
                print("Thanks for playing Goodbye ")
                break

    except ValueError:
        print("invalid input Please enter a number between 1 and 10.")

def Calculator():
    try:
        while True:
            print("Welcome to the Calculator")
            num1 = float(input("Enter the first number: "))
            operator = input("Enter an operator +, -, *, /: ")
            num2 = float(input("Enter the second number: "))
            
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2
            else:
                print("Invalid operator. Please use one of +, -, *, /.")
                continue
            
            print(f"The result of {num1} {operator} {num2} is: {result}")

            again = input("Do you want to perform another calculation or exit? y = again / n = exit: ").lower()
            if again != 'y':
                print("Thanks for using the calculato Goodbye")
                break

    except ValueError:
        print("Invalid input Please enter numeric values for numbers.")
    except ZeroDivisionError:
        print("Error Division by zero is not allowed.")

Game()
