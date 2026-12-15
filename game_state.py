"""
game_state.py - Round state and scoreboard for the card game '21'.

Holds WHERE the round is (whose turn / finished), the RESULT once it ends,
and the SCOREBOARD totals the UI shows. It contains no game rules and does
not import PyQt6: game_logic.py updates it, the UI only reads it.
"""


class Phase:
    """
    The stages a round moves through, in order:
    PLAYER_TURN -> DEALER_TURN -> ROUND_OVER
    (PLAYER_TURN can jump straight to ROUND_OVER if the player busts.)

    Plain string constants are used instead of an Enum so no extra
    module is needed and the values print readably.
    """
    PLAYER_TURN = "PLAYER_TURN"
    DEALER_TURN = "DEALER_TURN"
    ROUND_OVER = "ROUND_OVER"


class Result:
    """
    Possible outcomes of a round. The values are the messages the UI shows.
    """
    PLAYER_BUST = "Player busts. Dealer wins!"
    DEALER_BUST = "Dealer busts. Player wins!"
    PLAYER_WIN = "Player wins!"
    DEALER_WIN = "Dealer wins!"
    PUSH = "Push (tie)."


class GameState:
    """
    State of the current round.

    Attributes:
        phase (str): one of the Phase constants.
        result (str | None): one of the Result constants, or None while playing.
        player_total (int): player's hand total shown on the scoreboard.
        dealer_total (int): dealer's total shown on the scoreboard
                            (only the visible cards while one is hidden).
    """

    def __init__(self):
        # Start in a clean state, ready for a new round
        self.reset()

    def reset(self):
        """
        Put the state back to the start of a round:
        player's turn, no result yet, both totals 0.
        """
        # A new round always starts with the player's turn
        self.phase = Phase.PLAYER_TURN

        # No outcome until the round ends
        self.result = None

        # Nothing dealt yet, so both scoreboard totals start at 0
        self.player_total = 0
        self.dealer_total = 0

    # PHASE CHANGES

    def start_dealer_turn(self):
        """
        Move from the player's turn to the dealer's turn (player pressed Stand).
        """

        # Player pressed Stand, so control passes to the dealer
        self.phase = Phase.DEALER_TURN

    def end_round(self, result):
        """
        Finish the round and store its outcome.

        Parameters:
            result (str): one of the Result constants.
        """

        # The round is finished; store the outcome so the UI can show it
        self.phase = Phase.ROUND_OVER
        self.result = result

    # SCOREBOARD

    def update_totals(self, player_total, dealer_total):
        """
        Store the latest totals for the scoreboard.

        Parameters:
            player_total (int): the player's current hand total.
            dealer_total (int): the dealer total the player is allowed to see.
        """

        # Keep the latest totals so the scoreboard always shows current values
        self.player_total = player_total
        self.dealer_total = dealer_total

    # QUESTIONS THE UI / GAME LOGIC CAN ASK

    def is_player_turn(self):
        """
        Returns:
            bool: True if the player may still Hit or Stand.
        """

        # True only while it is the player's turn
        return self.phase == Phase.PLAYER_TURN

    def is_round_over(self):
        """
        Returns:
            bool: True once the round has a result.
        """
        # True only when the round is over
        return self.phase == Phase.ROUND_OVER
