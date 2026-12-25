# Rock Paper Scissors Game

import random

class Player:
    CHOICES = ("rock", "paper", "scissors", "lizard", "spock")

    def __init__(self, name):
        self.name = name
        self.move = None
        self.score = 0
    
    def increment_score(self):
        self.score += 1
    
    def reset_score(self):
        self.score = 0

class Human(Player):
    def __init__(self):
        super().__init__("Player 1")

    def choose(self):
        while True:
            user_choice = input(f"Please choose your move: rock (r), paper (p), scissors (s), lizard (l), or spock (sp): ").lower().strip()
            
            match user_choice:
                case "r":
                    self.move = "rock"
                    return
                case "p":
                    self.move = "paper"
                    return
                case "s":
                    self.move = "scissors"
                    return
                case "l":
                    self.move = "lizard"
                    return
                case "sp":
                    self.move = "spock"
                    return
                case "rock" | "paper" | "scissors" | "lizard" | "spock":
                    self.move = user_choice
                    return
                case _:
                    print("Invalid choice. Please try again.")

class Computer(Player):
    def __init__(self):
         super().__init__("Robo")

    def choose(self):
        self.move = random.choice(self.CHOICES)
        
class RPSGame:
    WINNING_SCORE = 5

    WINNING_COMBOS = {
        "rock": ["scissors", "lizard"],
        "paper": ["rock", "spock"],
        "scissors": ["paper", "lizard"],
        "lizard": ["paper", "spock"],
        "spock": ["scissors", "rock"]
    }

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

        if computer_choice in self.WINNING_COMBOS[player_choice]:
            print(f"{self._player.name} won this round!")
            self._player.increment_score()
        else:
            print(f"{self._computer.name} won this round!")
            self._computer.increment_score()

    def _play_again(self):
        answer = input("Would you like to play again? (y/n): ").lower().strip()
        return answer.startswith("y")

    def _determine_winner(self):
        if self._player.score > self._computer.score:
            return self._player.name
        else:
            return self._computer.name

    def _display_current_score(self):
        print(f"Current score: {self._player.score} - {self._computer.score}")

    def _is_match_over(self):
        return self._player.score == self.WINNING_SCORE or self._computer.score == self.WINNING_SCORE

    def play(self):
        self._display_welcome_message()

        while True:
            self._player.reset_score()
            self._computer.reset_score()

            while not self._is_match_over():
                self._player.choose()
                self._computer.choose()
                self._display_winner()
                self._display_current_score()

            print(f"{self._determine_winner()} won the game!")

            if not self._play_again():
                break

        self._display_goodbye_message()

game = RPSGame()
game.play()