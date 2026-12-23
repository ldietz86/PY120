"""
Approach to OOP

The classical approach to object-oriented programming is:

Write a textual description of the problem or exercise.
Extract the major nouns and verbs from the description.
Organize and associate the verbs with the nouns.
The nouns are the classes and the verbs are the behaviors or methods.

User chooses rock, paper or scissors.
Computer chooses rock, paper or scissors.
Paper wraps rock, scissors cut paper, rock smashes scissors.
Determine and display winner.
Tie = user and computer both choose same move.
"""

class Player:
    def __init__(self):
        pass

    def choose(self):
        pass

class Move:
    def __init__(self):
        pass

class Rule:
    def __init__(self):
        pass

    def compare(self, move1, move2):
        pass

class RPSGame:
    def __init___(self):
        self._human = Player()
        self._computer = Player()
    
    def _display_welcome_message(self):
        print("Welcome to Rock Paper Scissors!")

    def _display_goodbye_message(self):
        print("Thanks for playing Rock Paper Scissors!")

    def play(self):
        display_welcome_message()
        self._human.choose()
        self._computer.choose()
        display_winner()
        display_goodbye_message()

