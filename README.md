# Number Guessing Game and Word Counter

Python 3.10+, standard library only. Run with:

    python game_and_counter.py

## Scoring rule
Guess a number from 1 to 100 in up to 10 attempts. A win scores 100 minus 10 for
each wrong guess (first try: 100, tenth try: 10). A loss scores 0. Invalid input
does not use up an attempt. The best score is kept until the program closes.

## Word counter
Ignores case and punctuation, then shows total words, unique words and the top 10.
Common words such as "the" and "and" dominate the results because they are not
filtered out. `sample.txt` is a short example story; replace it with any text.
