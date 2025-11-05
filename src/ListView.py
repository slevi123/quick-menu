from PyQt6.QtWidgets import QLineEdit, QScrollArea, QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt, QSize

from Element import Element



class ListView(QScrollArea):
    def __init__(self):
        super().__init__()

        self.widget = QWidget()                 # Widget that contains the collection of Vertical Box
        self.vbox = QVBoxLayout()               # The Vertical Box that contains the Horizontal Boxes of  labels and buttons
     

        for i in range(1,50):
            object = Element(text=str(i))
            self.vbox.addWidget(object)

        
        self.widget.setLayout(self.vbox)

        #Scroll Area Properties
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        # self.setWidgetResizable(True)
        self.setWidget(self.widget)