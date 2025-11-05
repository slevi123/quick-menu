from PyQt6.QtWidgets import QLineEdit, QHBoxLayout, QWidget, QLabel
from InputEntry import InputEntry


class InputBar(QWidget):
    def __init__(self):
        super().__init__()
        self.prompt = QLabel("quick-menu")
        self.entry = InputEntry()

        layout = QHBoxLayout()
        layout.addWidget(self.prompt)
        layout.addWidget(self.entry)

        self.setLayout(layout)

