from PyQt6.QtWidgets import QLabel, QWidget, QHBoxLayout


class Element(QWidget):
    def __init__(self, text: str, icon: str = ""):
        super().__init__()

        self.element_icon = QLabel(icon)
        self.element_text = QLabel(text)

        self.layout = QHBoxLayout()

        self.layout.addWidget(self.element_icon)
        self.layout.addWidget(self.element_text)

        self.setLayout(self.layout)
    