import itertools

from mastermind_solver import score_guess, solve


class TestScoreGuess:
    def test_an_exact_match_scores_all_black_no_white(self):
        assert score_guess(("R", "G", "B", "Y"), ("R", "G", "B", "Y")) == (4, 0)

    def test_completely_disjoint_colors_score_zero_and_zero(self):
        assert score_guess(("R", "R", "R", "R"), ("G", "G", "G", "G")) == (0, 0)

    def test_the_classic_duplicate_color_white_peg_subtlety(self):
        """guess=(A,A,B,B) against secret=(A,B,A,A): position 0 is
        an exact black match; among the rest, the guess has A:1,B:2
        remaining and the secret has B:1,A:2 remaining, so white =
        min(1,2) for A + min(2,1) for B = 2 - a hand-verified
        ground truth for how duplicate colors are counted."""
        assert score_guess(("A", "A", "B", "B"), ("A", "B", "A", "A")) == (1, 2)


class TestSolvingExhaustively:
    def test_every_possible_secret_in_a_small_game_is_found(self):
        """The core correctness property: for every one of the 9
        possible secrets in a 3-color, length-2 game, the solver
        must find it, with the final guess made matching exactly."""
        colors = ("R", "G", "B")
        length = 2
        for secret in itertools.product(colors, repeat=length):
            guesses = solve(secret, colors, length, max_guesses=10)
            assert guesses is not None
            assert guesses[-1] == secret


class TestSolvingConsistency:
    def test_no_earlier_guess_already_matched_perfectly(self):
        """If an earlier guess had scored a perfect match, solving
        should have stopped there - verifying the loop doesn't
        keep guessing past success."""
        secret = ("G", "B", "R")
        colors = ("R", "G", "B")
        guesses = solve(secret, colors, 3, max_guesses=10)
        assert guesses is not None
        assert guesses[-1] == secret
        for guess in guesses[:-1]:
            assert score_guess(guess, secret) != (3, 0)
