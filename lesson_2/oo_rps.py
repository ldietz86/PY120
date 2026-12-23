# Rock Paper Scissors Game

import random

class Player:
    CHOICES = ("rock", "paper", "scissors")

    def __init__(self):
        self.score = 0

class Human(Player):
    def __init__(self):
        super().__init__()
        self.name = "Player"

    def choose(self):
        while True:
            user_choice = input(f"Please choose your move {self.CHOICES}: ").lower().strip()
            if user_choice not in self.CHOICES:
                print("Invalid option. Please try again.")
                continue
            return user_choice

class Computer(Player):
    def __init__(self):
         super().__init__()
         self.name = "Computer"

    def choose(self):
        choice = random.choice(self.CHOICES)
        return choice
        
class RPSGame:
    def __init__(self):
        self._player = Human()
        self._computer = Computer()

    def _display_welcome_message(self):
        print("Welcome to Rock Paper Scissors!")

    def _display_goodbye_message(self):
        print("Thanks for playing Rock Paper Scissors!")

    def _display_winner(self):
        player_choice = self._player.choose()
        computer_choice = self._computer.choose()

        print(f"You chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")

        if computer_choice == player_choice:
            print("It's a tie!")
            return

        if ((computer_choice == "rock" and player_choice == "scissors") or
            (computer_choice == "paper" and player_choice == "rock") or
            (computer_choice == "scissors" and player_choice == "paper")):
                print("Computer wins!")
        else:
                print("You win!")

    def play(self):
        self._display_welcome_message()
        self._display_winner()
        self._display_goodbye_message()

game = RPSGame()
game.play()