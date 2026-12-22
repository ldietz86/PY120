import random
import math

class GuessingGame:
    def __init__(self, lowest_num, highest_num):
        self.max_guesses = int(math.log2(highest_num - lowest_num + 1)) + 1
        self.lowest_num = lowest_num
        self.highest_num = highest_num
        self.num = random.randint(self.lowest_num, self.highest_num)
    
    def play(self):
        self.guesses = self.max_guesses
        self.num = random.randint(self.lowest_num, self.highest_num)
        
        while self.guesses > 0:
            if self.guesses > 1:
                print()
                print(f"You have {self.guesses} guesses remaining.")
            else:
                print()
                print(f"You have {self.guesses} guess remaining.")
                
            guess = input(f"Enter a number between {self.lowest_num} and {self.highest_num}: ")

            while not guess.isdigit() or not (self.lowest_num <= int(guess) <= self.highest_num):
                guess = input(f"Invalid guess. Enter a number between {self.lowest_num} and {self.highest_num}: ")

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

game = GuessingGame(8, 1234)
game.play()