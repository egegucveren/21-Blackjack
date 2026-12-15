"""
game_logic.py - Game model for the card game '21'.

This module holds ALL of the game rules and round state. It does not import
PyQt6 and knows nothing about the window: app.py (the UI) calls the methods
below and then redraws itself from the data they return.

Data structures:
- A card is a text string: rank followed by a suit symbol, e.g. 'A♠', '10♥', 'K♦'.
- A hand is a list of card strings, e.g. ['A♠', '7♦'].
- The deck is a shuffled list of 52 card strings plus an index (deck_position)
  pointing at the next card to deal.
"""

import random


class Game21:
    """
    Model of one round of '21' between a human player and a dealer.

    Attributes:
        deck (list[str]): the 52 shuffled cards for the current round.
        deck_position (int): index of the next card to be dealt from the deck.
        player_hand (list[str]): the player's cards, all face up.
        dealer_hand (list[str]): the dealer's cards; index 0 is the hidden card.
        dealer_hidden_revealed (bool): False until the dealer's first card is shown.
    """

    def __init__(self):
        # Start immediately with a fresh round
        self.new_round()

    # ROUND MANAGEMENT

    def new_round(self):
        """
        Prepare a new round: build and shuffle a fresh deck, reset the card
        pointer, empty both hands and hide the dealer's first card again.

        Cards are NOT dealt here; the UI calls deal_initial_cards() afterwards.
        """
        self.deck = self.create_deck()
        random.shuffle(self.deck)

        # Instead of removing cards from the deck,
        # we keep an index of the "next card" to deal.
        self.deck_position = 0

        # Hands start empty; cards will be dealt after UI calls deal_initial_cards()
        self.player_hand = []
        self.dealer_hand = []

        # The first dealer card starts hidden until Stand is pressed
        self.dealer_hidden_revealed = False

    def deal_initial_cards(self):
        """
        Deal two cards each to the player and the dealer.
        The dealer's first card (index 0) stays hidden until revealed.
        """
        self.player_hand = [self.draw_card(), self.draw_card()]
        self.dealer_hand = [self.draw_card(), self.draw_card()]

    # DECK AND CARD DRAWING

    def create_deck(self):
        """
        Create a standard 52-card deck represented as text strings, e.g.:
        'A♠', '10♥', 'K♦'.

        Ranks: A, 2–10, J, Q, K
        Suits: spades, hearts, diamonds, clubs (with unicode symbols)

        Returns:
            list[str]: 52 unique card strings, in order (not yet shuffled).
        """
        ranks = ["A"] + [str(n) for n in range(2, 11)] + ["J", "Q", "K"]
        suits = ["♠", "♥", "♦", "♣"]
        return [f"{rank}{suit}" for rank in ranks for suit in suits]

    def draw_card(self):
        """
        Return the next card in the shuffled deck and move the pointer on.

        A round can never use all 52 cards (a hand busts long before that),
        so the deck cannot run out within a single round.

        Returns:
            str: the card that was drawn, e.g. 'Q♣'.
        """
        card = self.deck[self.deck_position]
        self.deck_position += 1
        return card

    # HAND VALUES + ACE HANDLING

    def card_value(self, card):
        """
        Convert a card string into its numeric value.

        Rules:
        - Number cards = their number (2–10)
        - J, Q, K = 10
        - A is normally 11; hand_total() lowers it to 1 if needed

        Parameters:
            card (str): a card string such as 'A♠' or '10♥'.

        Returns:
            int: the card's value (Ace returned as 11).
        """
        rank = card[:-1]  # everything except the suit symbol

        if rank in ["J", "Q", "K"]:
            return 10

        if rank == "A":
            return 11  # Initially treat Ace as 11

        # Otherwise it's a number from 2 to 10
        return int(rank)

    def hand_total(self, hand):
        """
        Calculate the best possible total for a hand.

        Every Ace is first counted as 11. While the total is over 21 and there
        is still an Ace counted as 11, that Ace is changed to 1 (subtract 10).
        This always gives the highest total that does not bust, if one exists.
        e.g. ['A♠', 'A♥', '9♦'] -> 11 + 11 + 9 = 31 -> one Ace becomes 1 -> 21

        Parameters:
            hand (list[str]): the cards to total.

        Returns:
            int: the hand's best total (may be over 21 if the hand is bust).
        """
        total = sum(self.card_value(card) for card in hand)
        aces_as_eleven = sum(1 for card in hand if card[:-1] == "A")

        while total > 21 and aces_as_eleven > 0:
            total -= 10
            aces_as_eleven -= 1

        return total

    # PLAYER ACTIONS

    def player_hit(self):
        """
        Add one card to the player's hand.

        Returns:
            str: the new card, so the UI can display it.
        """
        card = self.draw_card()
        self.player_hand.append(card)
        return card

    def player_total(self):
        """
        Returns:
            int: the best total of the player's hand.
        """
        return self.hand_total(self.player_hand)

    def player_busted(self):
        """
        Returns:
            bool: True if the player's total is over 21.
        """
        return self.player_total() > 21

    # DEALER ACTIONS

    def reveal_dealer_card(self):
        """
        Turn the dealer's hidden first card face up. Called when the player
        presses Stand (or busts). After this the UI should show both dealer cards.
        """
        self.dealer_hidden_revealed = True

    def dealer_total(self):
        """
        Returns:
            int: the best total of the dealer's FULL hand, hidden card included.
                 Use dealer_visible_total() while the card is still hidden.
        """
        return self.hand_total(self.dealer_hand)

    def dealer_visible_total(self):
        """
        Total of only the dealer cards the player is allowed to see.

        While the first card is hidden it is left out, so the UI never gives
        away the hidden card's value. Once revealed this equals dealer_total().

        Returns:
            int: the total of the dealer's face-up cards.
        """
        if self.dealer_hidden_revealed:
            return self.dealer_total()
        return self.hand_total(self.dealer_hand[1:])

    def play_dealer_turn(self):
        """
        Reveal the hidden card, then play the dealer's turn: the dealer hits
        while their total is below 17 and stands on 17 or more. Aces are
        counted optimally, so a 'soft 17' (e.g. A + 6) stands.

        If the player has already bust the round is decided, so the dealer
        only reveals and does not draw.

        Returns:
            list[str]: the cards the dealer drew this turn (may be empty).
        """
        self.reveal_dealer_card()

        drawn = []
        if self.player_busted():
            return drawn

        while self.dealer_total() < 17:
            card = self.draw_card()
            self.dealer_hand.append(card)
            drawn.append(card)

        return drawn

    # WINNER DETERMINATION

    def decide_winner(self):
        """
        Decide the outcome of the round. Call after play_dealer_turn().

        Order of checks:
        1. Player over 21 -> dealer wins (even if the dealer would also bust).
        2. Dealer over 21 -> player wins.
        3. Otherwise the higher total wins; equal totals are a push (tie).

        Returns:
            str: one of
            - "Player busts. Dealer wins!"
            - "Dealer busts. Player wins!"
            - "Player wins!"
            - "Dealer wins!"
            - "Push (tie)."
        """
        player = self.player_total()
        dealer = self.dealer_total()

        if player > 21:
            return "Player busts. Dealer wins!"
        if dealer > 21:
            return "Dealer busts. Player wins!"
        if player > dealer:
            return "Player wins!"
        if dealer > player:
            return "Dealer wins!"
        return "Push (tie)."
