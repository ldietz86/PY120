# Rock Paper Scissors Game

import random

class Player:
    CHOICES = ("rock", "paper", "scissors")

    def __init__(self, name):
        self.name = name
        self.move = None
        self.score = 0

class Human(Player):
    def __init__(self):
        super().__init__("Player")

    def choose(self):
        while True:
            user_choice = input(f"Please choose your move {self.CHOICES}: ").lower().strip()
            if user_choice in self.CHOICES:
                self.move = user_choice
                break
            print("Invalid option. Please try again.")

class Computer(Player):
    def __init__(self):
         super().__init__("Computer")

    def choose(self):
        self.move = random.choice(self.CHOICES)
        
class RPSGame:
    def __init__(self):
        self._player = Human()
        self._computer = Computer()

    def _display_welcome_message(self):
        print("Welcome to Rock Paper Scissors!")

    def _display_goodbye_message(self):
        print("Thanks for playing Rock Paper Scissors!")

    def _display_winner(self):
        player_choice = self._player.move
        computer_choice = self._computer.move

        print(f"{self._player.name} chose: {player_choice}")
        print(f"{self._computer.name} chose: {computer_choice}")

        if computer_choice == player_choice:
            print("It's a tie!")
            return

        if ((computer_choice == "rock" and player_choice == "scissors") or
            (computer_choice == "paper" and player_choice == "rock") or
            (computer_choice == "scissors" and player_choice == "paper")):
                print(f"{self._computer.name} wins!")
        else:
                print(f"{self._player.name} wins!")
    
    def _play_again(self):
        answer = input("Would you like to play again? (y/n): ").lower().strip()
        return answer.startswith("y")

    def play(self):
        self._display_welcome_message()
        while True:
            self._player.choose()
            self._computer.choose()
            self._display_winner()
            if not self._play_again():
                break
        self._display_goodbye_message()

game = RPSGame()
game.play()