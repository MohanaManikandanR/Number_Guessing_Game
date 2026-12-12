# Number Guessing Game with Performance Analysis
A Python console game that generates a random integer, provides higher/lower feedback and tracks performance across completed games.

## Run
Requires Python 3. No third-party packages.
```sh
python number_guessing_game.py
```
Choose a difficulty, guess the number within the attempt limit, and select View performance to see statistics. Invalid guesses do not consume attempts. Completed games are saved to `game_history.csv` beside the script.

## Metrics
- Success rate = wins / completed games × 100.
- Average attempts = total valid guesses / completed games (including losses).
- Best winning attempt count = minimum guesses among won games.

Example: two completed games with 3 and 7 attempts, one win, give a 50% success rate and 5.00 average attempts.

## Concepts
Random numbers, loops, functions, dictionaries, lists, exception handling, CSV file handling and basic statistics.
