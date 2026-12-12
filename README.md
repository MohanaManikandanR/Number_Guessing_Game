# Number Guessing Game with Performance Analysis

A console-based Python game with random number generation, difficulty levels, attempt tracking, performance statistics and persistent CSV history.

## Features
- Three difficulty levels: Easy (1–50, 8 attempts), Medium (1–100, 7 attempts), Hard (1–200, 6 attempts).
- Higher/lower feedback, input validation and win/loss tracking.
- Total games, wins, losses, success rate, average attempts and best winning attempt count.
- CSV history retained between executions.

## Project structure
```text
Number_Guessing_Game/
├── docs/
│   ├── architecture.md
│   └── setup_guide.md
├── examples/
│   └── sample_output.txt
├── src/
│   └── number_guessing_game.py
├── tests/
│   ├── test_number_guessing_game.py
│   └── test_cases.md
├── .gitignore
└── README.md
```

## Run
Requires Python 3. No third-party packages or database required. From the repository root:
```powershell
python src/number_guessing_game.py
```
Choose 1 to play, 2 to view statistics, or 3 to exit. The program creates `src/game_history.csv` after a completed game. This local file is ignored by Git.

## Test
```powershell
python -m unittest discover -s tests -v
```
Tests use temporary CSV files and controlled random values, leaving real history untouched.

## Performance metrics
- Success rate = wins / completed games × 100.
- Average attempts = valid guesses / completed games (includes losses).
- Best performance = minimum attempts among won games, or N/A if no wins.

## Concepts
Functions, loops, conditionals, lists, dictionaries, exception handling, random numbers, pathlib, CSV file handling and unittest.

See [architecture](docs/architecture.md), [setup guide](docs/setup_guide.md), [sample output](examples/sample_output.txt) and [test cases](tests/test_cases.md).
