"""
Approach to OOP

The classical approach to object-oriented programming is:

Write a textual description of the problem or exercise.
Extract the major nouns and verbs from the description.
Organize and associate the verbs with the nouns.
The nouns are the classes and the verbs are the behaviors or methods.

Player chooses rock, paper or scissors.
Computer chooses rock, paper or scissors.
 -> paper wraps rock
 -> scissors cut paper
 -> rock smashes scissors
Determine and display winner.
Tie = user and computer both choose same move.
"""

import random

class Player:
    CHOICES = ("rock", "paper", "scissors")

    def __init__(self):
        self.score = 0

class Human(Player):
    def __init__(self):
        self.name = "Player"

    def choose(self):
        while True:
            user_choice = input(f"Please choose your move {self.CHOICES}: ").lower().strip()
            if user_choice not in self.CHOICES:
                print("Invalid option. Please try again.")
                continue
            print(f"{self.name} chose: {user_choice}")
            return user_choice

class Computer(Player):
    def __init__(self):
         super().__init__()
         self.name = "Computer"

    def choose(self):
        choice = random.choice(self.CHOICES)
        print(f"{self.name} chose: {choice}")
        return choice
        
# class Move:
#     def __init__(self):
#         pass

# class Rule:
#     def __init__(self):
#         pass

#     def compare(self, move1, move2):
#         pass

# class RPSGame:
#     def __init__(self):
#         self._human = Player()
#         self._computer = Player()
    
#     def _display_welcome_message(self):
#         print("Welcome to Rock Paper Scissors!")

#     def _display_goodbye_message(self):
#         print("Thanks for playing Rock Paper Scissors!")

#     def play(self):
#         self._display_welcome_message()
#         self._human.choose()
#         self._computer.choose()
#         display_winner()
#         self._display_goodbye_message()