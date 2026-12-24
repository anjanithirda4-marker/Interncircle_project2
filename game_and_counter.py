"""Number Guessing Game and Word Counter."""

import random
import string
from collections import Counter
from pathlib import Path

LOWEST, HIGHEST = 1, 100
MAX_ATTEMPTS = 10
START_SCORE = 100
PENALTY = 10  # points lost for each wrong guess
DEFAULT_FILE = Path(__file__).with_name("sample.txt")

# Apostrophes are deleted ("don't" -> "dont"); other punctuation becomes a
# space, so that joined words such as "well-known" stay separate.
APOSTROPHES = "'’‘"
SEPARATORS = "".join(c for c in string.punctuation if c != "'") + "“”—–…"
CLEANING_TABLE = str.maketrans(SEPARATORS, " " * len(SEPARATORS), APOSTROPHES)


# Keep asking until the player types a whole number inside the range.
def read_guess():
    while True:
        try:
            guess = int(input(f"Your guess ({LOWEST}-{HIGHEST}): "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if LOWEST <= guess <= HIGHEST:
            return guess
        print(f"The number must be from {LOWEST} to {HIGHEST}.")


# Play one round and return the score.
def play_round():
    secret = random.randint(LOWEST, HIGHEST)  # picked once per round
    print(f"\nI picked a number. You have {MAX_ATTEMPTS} attempts.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = read_guess()
        if guess == secret:
            score = START_SCORE - PENALTY * (attempt - 1)
            print(f"Correct! Attempts: {attempt}. Score: {score}")
            return score
        hint = "Too low" if guess < secret else "Too high"
        print(f"{hint}. Attempts left: {MAX_ATTEMPTS - attempt}")

    print(f"Out of attempts. The number was {secret}.")
    print(f"Attempts: {MAX_ATTEMPTS}. Score: 0")
    return 0


# Play rounds until the player stops; return the best score so far.
def play_game(best_score):
    while True:
        best_score = max(best_score, play_round())
        print(f"Best score: {best_score}")
        if input("Play again? (y/n): ").strip().lower() not in ("y", "yes"):
            return best_score


# Read a text file and return word counts, or None if it cannot be read.
def count_words(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except UnicodeDecodeError:
        print("That file is not UTF-8 text.")
        return None
    except OSError as error:
        print(f"Could not read the file: {error.strerror}")
        return None
    return Counter(text.lower().translate(CLEANING_TABLE).split())


# Print the totals and the ten most common words.
def show_report(counts):
    if not counts:
        print("The file has no words.")
        return
    top = counts.most_common(10)
    width = max(len(word) for word, _ in top) + 2
    print(f"\nTotal words : {sum(counts.values())}")
    print(f"Unique words: {len(counts)}\n")
    print(f"{'Word':<{width}}{'Count':>5}")
    for word, number in top:
        print(f"{word:<{width}}{number:>5}")


# Ask for a file name and report on it.
def run_word_counter():
    name = input("File path (press Enter for sample.txt): ").strip().strip('"')
    counts = count_words(name or DEFAULT_FILE)
    if counts is not None:
        show_report(counts)


# Start menu.
def main():
    best_score = 0
    while True:
        print("\n1) Play the game  2) Count words in a file  3) Quit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            best_score = play_game(best_score)
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
