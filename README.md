# mastermind-solver

A Mastermind solver - built entirely from scratch - narrows down
the secret code by candidate elimination: every guess's black/white
peg feedback rules out every remaining candidate that wouldn't have
produced that same feedback, and the next guess is chosen to
minimize the worst-case number of candidates still left afterward.

## Decisions worth knowing

- **Scoring (black/white pegs)**: black counts exact position
  matches. White counts color overlap among what's left after
  removing exact matches, color by color, never counting more
  overlap than either side actually still has of that color - the
  classic duplicate-color subtlety most naive implementations get
  wrong.
- **Why any guess's feedback eliminates candidates**: feedback is
  deterministic, so any remaining candidate that would have scored
  differently against the guess just made cannot be the real
  secret, and is removed.
- **Minimax guess selection, not a blind guess**: different guesses
  split the remaining candidates differently across their possible
  feedback scores. Scoring every remaining candidate as a potential
  next guess against every other remaining candidate, then picking
  whichever leaves the smallest worst-case group, guarantees the
  fastest guaranteed progress against an adversarial secret.

## Usage

```python
from mastermind_solver import solve

colors = ("R", "G", "B", "Y", "O", "P")
solve(secret=("G", "R", "B", "Y"), colors=colors, length=4)
# [('R','R','G','G'), ..., ('G','R','B','Y')]
```

## Tests

`pytest` (5 tests, including a hand-verified duplicate-color
scoring case and exhaustive verification over every secret in a
small game) plus an end-to-end demo: the classic 6-color 4-peg game
(solved in 5 guesses, matching Knuth's known bound) and a secret
with a repeated color.

- `test_every_possible_secret_in_a_small_game_is_found` is the
  strongest available correctness check - every one of the 9
  possible secrets in a 3-color, length-2 game must be found, with
  the final guess matching exactly.

## Known limitations

- Uses the remaining candidates themselves as the pool of possible
  next guesses, not the full code space (Knuth's original
  algorithm) - a simplification that still eliminates efficiently
  but can occasionally take one guess more than the theoretical
  minimum for a given game size.
- Minimax guess selection is O(candidates²) per guess, which is
  fine for the classic 6-color 4-peg game's candidate counts but
  would become slow for much larger color counts or code lengths.
