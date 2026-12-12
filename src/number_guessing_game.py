import csv
import random
from pathlib import Path

FILE = Path(__file__).with_name("game_history.csv")
FIELDS = ["difficulty", "attempts", "won"]
LEVELS = {"1": ("Easy", 50, 8), "2": ("Medium", 100, 7), "3": ("Hard", 200, 6)}


def read_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter an integer from {low} to {high}.")


def load_history():
    if not FILE.exists():
        return []
    with FILE.open(newline="", encoding="utf-8") as file:
        rows = []
        for row in csv.DictReader(file):
            attempts = int(row["attempts"])
            if attempts < 1 or row["won"] not in ("0", "1"):
                raise ValueError("Invalid history record")
            rows.append({"difficulty": row["difficulty"], "attempts": attempts,
                         "won": int(row["won"])})
        return rows


def save_result(result):
    new_file = not FILE.exists() or FILE.stat().st_size == 0
    with FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow(result)


def play_game():
    print("\n1. Easy (1-50, 8 attempts)\n2. Medium (1-100, 7 attempts)\n3. Hard (1-200, 6 attempts)")
    level, upper, limit = LEVELS[str(read_int("Difficulty: ", 1, 3))]
    target = random.randint(1, upper)
    won = 0
    for attempt in range(1, limit + 1):
        guess = read_int(f"Attempt {attempt}/{limit}: ", 1, upper)
        if guess == target:
            print("Correct! You won.")
            won = 1
            break
        print("Too low!" if guess < target else "Too high!")
    if not won:
        print(f"Game over. The number was {target}.")
    return {"difficulty": level, "attempts": attempt, "won": won}


def show_statistics(history):
    if not history:
        print("No games played yet.")
        return
    total = len(history)
    wins = sum(game["won"] for game in history)
    average = sum(game["attempts"] for game in history) / total
    winning_attempts = [game["attempts"] for game in history if game["won"]]
    print("\n--- Performance Analysis ---")
    print(f"Total games: {total}\nWins: {wins}\nLosses: {total - wins}")
    print(f"Success rate: {wins / total * 100:.2f}%")
    print(f"Average attempts (all games): {average:.2f}")
    print(f"Best winning attempt count: {min(winning_attempts) if winning_attempts else 'N/A'}")


def main():
    try:
        history = load_history()
        while True:
            print("\n1. Play game\n2. View performance\n3. Exit")
            choice = read_int("Choice: ", 1, 3)
            if choice == 1:
                result = play_game()
                save_result(result)
                history.append(result)
            elif choice == 2:
                show_statistics(history)
            else:
                print("Goodbye!")
                break
    except (OSError, ValueError, KeyError) as error:
        print(f"History error: {error}")
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended.")


if __name__ == "__main__":
    main()
