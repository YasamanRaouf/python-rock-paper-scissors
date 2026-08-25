import random
from typing import List


class RockPaperScissors:
    """
    Main class for the Rock, Paper, Scissors game.
    """

    def __init__(self):
        self.choices: List[str] = ['rock', 'paper', 'scissors']
        self.player_score: int = 0
        self.computer_score: int = 0
        self.ties: int = 0

    def get_user_choice(self) -> str:
        """Get and validate the user's choice.

        :return: User's choice as a string
        """
        user_choice: str = input(
            "Enter your choice (rock/paper/scissors): "
        ).lower()

        if user_choice in self.choices:
            return user_choice

        print(
            "Invalid choice. Please make sure your choice is "
            "'rock', 'paper' or 'scissors'."
        )
        return self.get_user_choice()

    def get_computer_choice(self) -> str:
        """Generate a random choice for the computer.

        :return: Computer's choice as a string
        """
        return random.choice(self.choices)

    def decide_winner(
        self,
        user_choice: str,
        computer_choice: str
    ) -> str:
        """Determine the winner based on the game rules.

        :param user_choice: The user's choice
        :param computer_choice: The computer's choice
        :return: Game result as a string
        """
        if user_choice == computer_choice:
            return "It's a tie!"

        if (
            (user_choice == 'rock' and computer_choice == 'scissors')
            or (user_choice == 'scissors' and computer_choice == 'paper')
            or (user_choice == 'paper' and computer_choice == 'rock')
        ):
            return "Congratulations, you won!"

        return "Oh no, the computer won!"

    def update_score(self, result: str) -> None:
        """Update the score based on the game result.

        :param result: Result returned by decide_winner
        """
        if result == "Congratulations, you won!":
            self.player_score += 1
        elif result == "Oh no, the computer won!":
            self.computer_score += 1
        else:
            self.ties += 1

    def display_score(self) -> None:
        """Display the current game score."""
        print(
            f"Score — You: {self.player_score} | "
            f"Computer: {self.computer_score} | "
            f"Ties: {self.ties}"
        )

    def play(self) -> None:
        """Play one round of Rock, Paper, Scissors."""
        user_choice: str = self.get_user_choice()
        computer_choice: str = self.get_computer_choice()

        print(f"Computer chose: {computer_choice}")

        result: str = self.decide_winner(
            user_choice,
            computer_choice
        )

        print(result)

        self.update_score(result)
        self.display_score()


if __name__ == '__main__':
    game = RockPaperScissors()

    while True:
        game.play()

        continue_game = input(
            "Do you want to play again? "
            "(Enter any key to continue or 'q' to quit): "
        )

        if continue_game.lower() == 'q':
            print("Thanks for playing!")
            break