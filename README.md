````markdown
# python-rock-paper-scissors

A command-line Rock Paper Scissors game built with Python using an object-oriented approach.

The player competes against the computer, which randomly selects rock, paper, or scissors. After each round, the winner is determined based on the standard game rules, and the score is updated. The player can continue playing or quit the game between rounds.

## Features

- Interactive command-line gameplay
- Random computer choices
- Input validation
- Automatic winner determination
- Score tracking
- Separate tracking for player wins, computer wins, and ties
- Replay functionality
- Option to quit the game
- Object-oriented game structure
- Type hints

## Project Structure

```text
python-rock-paper-scissors/
├── src/
│   └── game.py
├── README.md
└── .gitignore
````

## Requirements

* Python 3.6+

The project uses only Python's standard library and requires no external dependencies.

## How to Run

Clone the repository:

```bash
git clone https://github.com/YasamanRaouf/python-rock-paper-scissors.git
cd python-rock-paper-scissors
```

Run the game:

```bash
python src/game.py
```

Follow the on-screen prompts to make your choice:

```text
rock
paper
scissors
```

After each round, the result and current score are displayed.

Enter `q` when prompted to quit the game.

## Example

```text
Enter your choice (rock/paper/scissors): rock
Computer chose: scissors
Congratulations, you won!
Score — You: 1 | Computer: 0 | Ties: 0

Do you want to play again? (Enter any key to continue or 'q' to quit):
```

## Concepts & Skills

* Object-oriented programming
* Classes and methods
* Type hints
* Random number generation
* User input validation
* Conditional logic
* Game state management
* Score tracking

```
```
