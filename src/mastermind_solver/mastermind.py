"""A Mastermind solver - built from scratch - narrows down the
secret code by candidate elimination: every guess's black/white peg
feedback rules out every remaining candidate that wouldn't have
produced that same feedback against the real secret, and the next
guess is chosen to minimize the worst-case number of candidates
still left afterward.

## Scoring a guess (the black/white peg count)

Black pegs count positions where the guess exactly matches the
secret. White pegs count colors that are present in both but in the
wrong position - computed by removing every exact match first, then
counting, color by color, how many of each remaining color overlap
between what's left of the guess and what's left of the secret
(never double-counting a color beyond how many copies either side
actually still has).

## Why any guess's feedback eliminates candidates

Feedback is deterministic: a secret code produces exactly one
(black, white) score against a given guess. So any remaining
candidate that would have produced a *different* score against that
guess cannot be the real secret, and is removed from consideration.
Repeating this after every guess shrinks the remaining candidate
set monotonically until only the secret itself is left.

## Why the next guess is chosen by minimax, not guessed blindly

Different guesses split the remaining candidates differently across
the possible feedback scores they could produce. A guess that, in
its worst case, leaves many candidates still possible makes for a
risky next step; a guess whose worst-case split is as small as
possible guarantees the fastest progress against an adversarial
secret. Scoring every remaining candidate as a potential next guess
against every *other* remaining candidate, then picking the one
whose largest resulting group is smallest, is exactly that
guarantee.
"""

from __future__ import annotations

import itertools
from collections import Counter

__all__ = ["score_guess", "solve"]


def score_guess(guess, secret):
    """Returns `(black, white)` pegs for `guess` against `secret`."""
    black = sum(g == s for g, s in zip(guess, secret))

    secret_remaining = Counter(s for g, s in zip(guess, secret) if g != s)
    guess_remaining = Counter(g for g, s in zip(guess, secret) if g != s)
    white = sum(min(count, secret_remaining[color]) for color, count in guess_remaining.items())

    return black, white


def _best_guess(candidates):
    if len(candidates) == 1:
        return candidates[0]

    best = None
    best_worst_case = None

    for guess in candidates:
        buckets = Counter(score_guess(guess, candidate) for candidate in candidates)
        worst_case = max(buckets.values())
        if best_worst_case is None or worst_case < best_worst_case:
            best_worst_case = worst_case
            best = guess

    return best


def solve(secret, colors, length, max_guesses=15):
    """`secret` is the code to find (a tuple/list of colors from
    `colors`, length `length`) - used only to compute feedback, as
    a real game's board would. Returns the list of guesses made
    (ending with the correct one), or `None` if not solved within
    `max_guesses`."""
    candidates = list(itertools.product(colors, repeat=length))
    guesses_made = []

    for _ in range(max_guesses):
        guess = _best_guess(candidates)
        guesses_made.append(guess)

        feedback = score_guess(guess, secret)
        if feedback == (length, 0):
            return guesses_made

        candidates = [c for c in candidates if score_guess(guess, c) == feedback]
        if not candidates:
            return None

    return None
