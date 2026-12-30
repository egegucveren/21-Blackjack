from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt6.QtCore import Qt
import sys
import os

# this project should use a modular approach - try to keep UI logic and game logic separate
from game_logic import Game21
from game_state import Result

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Game of 21")

        # set the windows dimensions
        self.setGeometry(200, 200, 400, 400)

        self.game = Game21()

        self.initUI()

    def initUI(self):
        # Create and arrange widgets and layout. Remove pass when complete.
        pass
        # TODO: Dealer Section with cards

        # TODO: Player Section with cards

        #  TODO: Buttons for hit, stand, new round

        #  TODO: Feedback

        #  TODO: Add widgets to layout

        # connect each button to the method it should run
        self.hitButton.clicked.connect(self.on_hit)
        self.standButton.clicked.connect(self.on_stand)
        self.newRoundButton.clicked.connect(self.on_new_round)

        # Start the first round when the app opens
        self.new_round_setup()


    # BUTTON ACTIONS

    def on_hit(self):
        # Player takes a card
        # Runs when the player clicks Hit

        # Get one new card from the game
        card = self.game.player_hit()

        # Stop if the round is already over
        if card is None:
            return

        # Show the new card on the screen
        self.add_card(self.playerCardsLayout, card)

        # Update the player total
        self.playerTotalLabel.setText("Total: " + str(self.game.player_total()))

        # Player loses if the total is over 21
        if self.game.player_total() > 21:
          # TODO: what should happen if a player goes over 21? Remove pass when complete
          pass
          # Show the hidden dealer card
          self.update_dealer_cards(full=True)
          # Show the result and turn off the buttons
          self.end_round()

    def on_stand(self):
        # TODO: Player ends turn; dealer reveals their hidden card and plays. Remove pass when complete
        pass
        # Runs when the player clicks Stand

        # Dealer takes their turn
        self.game.play_dealer_turn()

        # Show all the dealer cards
        self.update_dealer_cards(full=True)

        # Show the result and turn off the buttons
        self.end_round()

    def on_new_round(self):
        # Runs when the player clicks New Round

        # Reset the game
        self.game.new_round()

        # Set up the screen for the new round
        self.new_round_setup()

    # HELPER METHODS

    def clear_layout(self, layout):
        # Remove all widgets from a layout
        # Remove all the cards from a layout

        # Keep going until the layout is empty
        while layout.count():
            # Take out the first item
            item = layout.takeAt(0)
            # Get the card inside the item
            widget = item.widget()
            # Delete the card if there is one
            if widget:
                widget.deleteLater()

    def add_card(self, layout, card_text):
        # Create a QLabel showing the card value and add it to the chosen layout.
        # Make a label with the card text on it
        label = QLabel(card_text)

        # Put the card on the screen
        layout.addWidget(label)

        # Mark it as a card for the stylesheet
        label.setProperty("card", True)

    def update_dealer_cards(self, full=False):
        # Show dealer cards; hide the first card until revealed
        # Show all the cards only when full is True

        # Remove the old cards first
        self.clear_layout(self.dealerCardsLayout)

        # Go through the dealer cards one by one
        for i, card in enumerate(self.game.dealer_hand):
            if i == 0 and not full:
                # Hide the first card
                self.add_card(self.dealerCardsLayout, "??")   # face-down
            else:
                # Show the card
                self.add_card(self.dealerCardsLayout, card)

        # TODO: update relevant labels in response to dealer actions. Remove pass when complete
        if full:
            pass
            # Show the full dealer total
            self.dealerTotalLabel.setText("Total: " + str(self.game.dealer_total()))
        else:
            pass
            # Show the total of the visible cards only
            self.dealerTotalLabel.setText("Total: " + str(self.game.dealer_visible_total()))

    def new_round_setup(self):
        # TODO: Prepare a fresh visual layout
        # Get the screen ready for a new round

        # Remove the old cards
        self.clear_layout(self.playerCardsLayout)
        self.clear_layout(self.dealerCardsLayout)

        # TODO: update relevant labels (reset dealer and player totals)
        # Clear the old result
        self.resultLabel.setText("")

        # clears the outcome property so the last round's colour is removed
        self.resultLabel.setProperty("outcome", "")
        # clears the style currently applied to the result label
        self.resultLabel.style().unpolish(self.resultLabel)
        # reapplies the stylesheet so the label goes back to its normal look
        self.resultLabel.style().polish(self.resultLabel)

        # TODO: display new cards for dealers and players
        # Deal the first cards
        self.game.deal_initial_cards()

        # Show the player cards
        for card in self.game.player_hand:
            self.add_card(self.playerCardsLayout, card)

        # Show the dealer cards with the first one hidden
        self.update_dealer_cards()

        # Show the player total
        self.playerTotalLabel.setText("Total: " + str(self.game.player_total()))

        # TODO: enable buttons for Stand and Hit - Remove pass when complete
        pass
        # Turn on the buttons
        self.hitButton.setEnabled(True)
        self.standButton.setEnabled(True)

        # Informs the player that it's their turn on the turn label
        self.turnLabel.setText("Your turn")


    def end_round(self):
        # TODO: Disable button actions after the round ends. Remove pass when complete
        pass
        # Turn off Hit and Stand when the round ends
        self.hitButton.setEnabled(False)
        self.standButton.setEnabled(False)

        # Get the result from the game
        result = self.game.state.result

        # Choose the message and the outcome for each result
        if result == Result.PLAYER_WIN:
            message = "You win!"
            outcome = "win"
        elif result == Result.DEALER_BUST:
            message = "Dealer went over 21. You win!"
            outcome = "win"
        elif result == Result.DEALER_WIN:
            message = "Dealer wins. You lose!"
            outcome = "lose"
        elif result == Result.PLAYER_BUST:
            message = "You went over 21. You lose!"
            outcome = "lose"
        # Anything left must be a tie so the outcome is push
        else:
            message = "Push. It is a tie!"
            outcome = "push"

        # Show the message on the screen
        self.resultLabel.setText(message)

        #sets the result labels outcome property to win lose or push so the stylesheet can pick the right colour
        self.resultLabel.setProperty("outcome", outcome)

        # clears the style currently applied to the result label
        self.resultLabel.style().unpolish(self.resultLabel)

        # reapplies the stylesheet to the result label so it shows the colour for the new outcome
        self.resultLabel.style().polish(self.resultLabel)

        # It changes the turn labels text to Round over
        self.turnLabel.setText("Round over")


# complete

if __name__ == '__main__':
    app = QApplication(sys.argv)
    # find the folder that app.py is in
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # build the path to assets/styles.qss inside that folder
    style_path = os.path.join(base_dir, "assets", "styles.qss")
    # open the stylesheet and apply it to the whole app
    with open(style_path, encoding="utf-8") as f:
        app.setStyleSheet(f.read())
    # macOS only fix for icons appearing
    app.setAttribute(Qt.ApplicationAttribute.AA_DontShowIconsInMenus, False)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())