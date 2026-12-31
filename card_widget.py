from PyQt6.QtWidgets import QLabel
from PyQt6.QtCore import Qt


# A label that looks like a playing card
class CardWidget(QLabel):

    def __init__(self, card_text, hidden=False):
        super().__init__()

        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFixedSize(80, 110)

        # Hide dealer card
        if hidden or card_text == "??":
            self.setText("?")
            self.setObjectName("hiddenCard")
        else:
            self.setText(card_text)

            # The object name picks the card colour in styles.qss
            if "♥" in card_text or "♦" in card_text:
                self.setObjectName("redCard")
            else:
                self.setObjectName("blackCard")