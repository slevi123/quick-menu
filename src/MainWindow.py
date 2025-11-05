import sys

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QVBoxLayout, QWidget

from InputBar import InputBar
from ListView import ListView



# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("quick-menu")

        self.input = InputBar()
        self.listview = ListView()
        # button = QLabel("Press Me!")


        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.listview)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()