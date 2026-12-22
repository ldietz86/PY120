import random

class GuessingGame:
    def __init__(self):
        self.guesses = 7
        self.num = random.randint(1, 100)
    
    def play(self):
        self.guesses = 7
        self.num = random.randint(1, 100)
        
        while self.guesses > 0:
            if self.guesses > 1:
                print()
                print(f"You have {self.guesses} guesses remaining.")
            else:
                print()
                print(f"You have {self.guesses} guess remaining.")
                
            guess = input("Enter a number between 1 and 100: ")

            while not guess.isdigit() or not (1 <= int(guess) <= 100):
                guess = input("Invalid guess. Enter a number between 1 and 100: ")

            guess = int(guess)
            
            if guess == self.num:
                print("That's the number\nYou won!")
                return
            elif guess < self.num:
                print("Your guess is too low.")
                self.guesses -= 1  
            else:
                print("Your guess is too high.")
                self.guesses -= 1
            
        print("You have no more guesses. You lost!")

game = GuessingGame()
game.play()