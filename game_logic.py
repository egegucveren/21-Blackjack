"""
game_logic.py - Game model for the card game '21'.

Connects the parts of the game and controls the order of a round. It does not
import PyQt6: app.py (the UI) calls the methods below and then redraws itself
from the data they return.

Uses:
- Deck (Person 1): .shuffle(), .draw() -> Card
- Hand (Person 1): .add(card), .total(), .cards, .is_bust()
- Dealer: the dealer's hand, hidden card and hit/stand policy
- GameState: whose turn it is, the result and the scoreboard totals

Cards are given to the UI as text (str(card)), e.g. 'A♠' or '10♥'.
"""

from deck import Deck
from hand import Hand
from dealer import Dealer
from game_state import GameState, Result


class Game21:
    """
    Model of one round of '21' between a human player and a dealer.

    Attributes:
        deck (Deck): the shuffled cards for the current round.
        player (Hand): the player's cards, all face up.
        dealer (Dealer): the dealer's side of the round.
        state (GameState): phase, result and scoreboard totals.
    """

    def __init__(self):
        # Create the dealer and state once; new_round() resets them
        self.dealer = Dealer()
        self.state = GameState()

        # Start immediately with a fresh round
        self.new_round()

    # ROUND MANAGEMENT

    def new_round(self):
        """
        Prepare a new round: fresh shuffled deck, empty hands, clean state.

        Cards are NOT dealt here; the UI calls deal_initial_cards() afterwards.
        """
        # A full, shuffled deck for every round
        self.deck = Deck()
        self.deck.shuffle()

        # Empty both hands and hide the dealer's first card again
        self.player = Hand()
        self.dealer.reset()

        # Back to the player's turn with no result
        self.state.reset()

    def deal_initial_cards(self):
        """
        Deal two cards each to the player and the dealer.
        The dealer's first card stays hidden until revealed.
        """
        # Two cards each, one at a time
        for _ in range(2):
            self.player.add(self.deck.draw())
            self.dealer.take_card(self.deck.draw())

        self.update_scoreboard()

    def update_scoreboard(self):
        """
        Copy the current totals into the state for the scoreboard.
        """
        # Only the visible dealer total, so the hidden card stays secret
        self.state.update_totals(self.player_total(), self.dealer_visible_total())

    # CARDS FOR THE UI

    @property
    def player_hand(self):
        """
        Returns:
            list[str]: the player's cards as text.
        """
        # The UI labels need text, not Card objects
        return [str(card) for card in self.player.cards]

    @property
    def dealer_hand(self):
        """
        Returns:
            list[str]: the dealer's cards as text; index 0 is the hidden card.
        """
        # The UI labels need text, not Card objects
        return [str(card) for card in self.dealer.hand.cards]

    # PLAYER ACTIONS

    def player_hit(self):
        """
        Add one card to the player's hand. If the player busts, the dealer's
        card is revealed and the round ends.

        Returns:
            str | None: the new card, or None if it is not the player's turn.
        """
        # Ignore Hit once the player's turn is over
        if not self.state.is_player_turn():
            return None

        card = self.deck.draw()
        self.player.add(card)

        # A bust ends the round immediately
        if self.player_busted():
            self.dealer.reveal_hole_card()
            self.state.end_round(self.decide_winner())

        self.update_scoreboard()
        return str(card)

    def player_total(self):
        """
        Returns:
            int: the best total of the player's hand.
        """
        return self.player.total()

    def player_busted(self):
        """
        Returns:
            bool: True if the player's total is over 21.
        """
        return self.player.is_bust()

    # DEALER ACTIONS

    def dealer_total(self):
        """
        Returns:
            int: the dealer's FULL total, hidden card included.
                 Use dealer_visible_total() while the card is still hidden.
        """
        return self.dealer.total()

    def dealer_visible_total(self):
        """
        Returns:
            int: the total of the dealer's face-up cards.
        """
        return self.dealer.visible_total()

    def play_dealer_turn(self):
        """
        The player pressed Stand: play the dealer's turn and end the round.
        The outcome is then available in state.result.

        Returns:
            list[str]: the cards the dealer drew (empty if the dealer drew
                       none or it was not the player's turn to stand).
        """
        # Ignore Stand if the round is already over (e.g. the player bust)
        if not self.state.is_player_turn():
            return []

        # The dealer reveals the hidden card and draws up to 17 or more
        self.state.start_dealer_turn()
        drawn = self.dealer.play(self.deck)

        # Both hands are final, so store the outcome
        self.state.end_round(self.decide_winner())
        self.update_scoreboard()

        return [str(card) for card in drawn]

    # WINNER DETERMINATION

    def decide_winner(self):
        """
        Compare the two hands. The UI can read the outcome from state.result.

        Returns:
            str: one of the Result constants.
        """
        # Check the player's bust first: the dealer wins even if both bust
        if self.player_busted():
            return Result.PLAYER_BUST
        if self.dealer.hand.is_bust():
            return Result.DEALER_BUST

        # Nobody bust, so the higher total wins
        if self.player_total() > self.dealer_total():
            return Result.PLAYER_WIN
        if self.dealer_total() > self.player_total():
            return Result.DEALER_WIN
        return Result.PUSH
