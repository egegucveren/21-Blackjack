import os

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QScrollArea
)

from PyQt6.QtCore import Qt
from card_widget import CardWidget


class MainWindow(QMainWindow):

    def initUI(self):

        self.setWindowTitle("Blackjack")
        self.resize(750, 650)
        self.setMinimumSize(440, 620)

        gamePanel = QWidget()
        gamePanel.setObjectName("mainPanel")
        self.setCentralWidget(gamePanel)

        screenLayout = QVBoxLayout()
        gamePanel.setLayout(screenLayout)

        screenLayout.setContentsMargins(12, 12, 12, 12)
        screenLayout.setSpacing(8)

        topRow = QHBoxLayout()

        emptySpace = QWidget()
        emptySpace.setFixedWidth(120)

        heading = QLabel("Blackjack")
        heading.setObjectName("title")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.themeButton = QPushButton("Light Mode")
        self.themeButton.setFixedWidth(120)
        self.themeButton.clicked.connect(self.change_theme)

        topRow.addWidget(emptySpace)
        topRow.addWidget(heading, 1)
        topRow.addWidget(self.themeButton)

        screenLayout.addLayout(topRow)

        self.scoreLabel = QLabel(
            "Wins: 0  |  Losses: 0  |  Pushes: 0"
        )

        self.scoreLabel.setObjectName("scoreLabel")
        self.scoreLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        screenLayout.addWidget(self.scoreLabel)

        tablePanel = QWidget()
        tablePanel.setObjectName("tablePanel")

        tableLayout = QVBoxLayout()
        tablePanel.setLayout(tableLayout)

        tableLayout.setContentsMargins(12, 12, 12, 12)
        tableLayout.setSpacing(6)

        dealerName = QLabel("Dealer")
        dealerName.setObjectName("handName")
        dealerName.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.dealerTotalLabel = QLabel("Total: 0")
        self.dealerTotalLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        tableLayout.addWidget(dealerName)
        tableLayout.addWidget(self.dealerTotalLabel)

        self.dealerCardsLayout = self.create_card_area(tableLayout)

        tableLayout.addStretch()

        playerName = QLabel("Player")
        playerName.setObjectName("handName")
        playerName.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.playerTotalLabel = QLabel("Total: 0")
        self.playerTotalLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        tableLayout.addWidget(playerName)
        tableLayout.addWidget(self.playerTotalLabel)

        self.playerCardsLayout = self.create_card_area(tableLayout)

        self.turnLabel = QLabel("Your turn")
        self.turnLabel.setObjectName("turnLabel")
        self.turnLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.resultLabel = QLabel("")
        self.resultLabel.setObjectName("resultLabel")
        self.resultLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.resultLabel.setWordWrap(True)
        self.resultLabel.setMinimumHeight(24)

        tableLayout.addWidget(self.turnLabel)
        tableLayout.addWidget(self.resultLabel)

        screenLayout.addWidget(tablePanel, 1)

        actionRow = QHBoxLayout()

        self.hitButton = QPushButton("Hit")
        self.hitButton.setObjectName("hitButton")

        self.standButton = QPushButton("Stand")
        self.standButton.setObjectName("standButton")

        self.newRoundButton = QPushButton("New Round")
        self.newRoundButton.setObjectName("newRoundButton")

        actionRow.addWidget(self.hitButton)
        actionRow.addWidget(self.standButton)
        actionRow.addWidget(self.newRoundButton)

        screenLayout.addLayout(actionRow)

        stylePath = os.path.join(
            os.path.dirname(__file__), "assets", "styles.qss"
        )

        with open(stylePath, encoding="utf-8") as file:
            self.gameStyle = file.read()

        self.darkMode = True
        self.setObjectName("darkWindow")
        self.setStyleSheet(self.gameStyle)

        minimum = self.minimumSizeHint()

        self.setMinimumSize(
            max(440, minimum.width()),
            max(620, minimum.height())
        )

    def create_card_area(self, screenLayout):

        cardArea = QScrollArea()
        cardArea.setWidgetResizable(True)
        cardArea.setFixedHeight(132)

        cardArea.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        cardPanel = QWidget()
        cardPanel.setObjectName("cardContainer")

        cards = QHBoxLayout()
        cards.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cards.setContentsMargins(0, 0, 0, 0)
        cards.setSpacing(6)

        cardPanel.setLayout(cards)
        cardArea.setWidget(cardPanel)

        screenLayout.addWidget(cardArea)

        return cards

    def add_card(self, layout, card_text):
        layout.addWidget(CardWidget(card_text))

    def change_theme(self):

        self.darkMode = not self.darkMode

        if self.darkMode:
            self.setObjectName("darkWindow")
            self.themeButton.setText("Light Mode")
        else:
            self.setObjectName("lightWindow")
            self.themeButton.setText("Dark Mode")

        self.setStyleSheet("")
        self.setStyleSheet(self.gameStyle)

    def update_score(self, wins, losses, pushes):

        self.scoreLabel.setText(
            "Wins: " + str(wins) +
            "  |  Losses: " + str(losses) +
            "  |  Pushes: " + str(pushes)
        )