# Setup guide

1. Install Python 3 if needed and open the repository root in VS Code.
2. Open the PowerShell terminal and run `python --version`.
3. Run `python src/number_guessing_game.py`.
4. Select 1 and a difficulty; enter guesses until a win or loss.
5. Select 2 for performance analysis; select 3 to exit.
6. Restart and select 2 to verify persistence.
7. Run `python -m unittest discover -s tests -v` for automated checks.

If `python` is unavailable on Windows, try `py -3` in its place. No pip installation is needed. History is saved next to the source file, not in a database. To preserve history from the previous root-level implementation, copy the old `game_history.csv` to `src/game_history.csv` if no new history exists there. Back it up first. Do not commit personal history files.
