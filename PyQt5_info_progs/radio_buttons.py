import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QRadioButton, QButtonGroup, QLabel,QVBoxLayout, QWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,700,700)
        self.radio1 = QRadioButton("Visa", self)
        self.radio2 = QRadioButton("MasterCard", self)
        self.radio3 = QRadioButton("PayPal", self)
        self.radio4 = QRadioButton("In Store", self)
        self.radio5 = QRadioButton("Cash on Delivery", self)
        self.button_grp1 = QButtonGroup(self) #Creates a button group for the first three radio button
        self.button_grp2 = QButtonGroup(self) #Creates a button group for the last two radio buttons


        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.button_grp1.addButton(self.radio1) #Used to add  a radio button to a button group.
        self.button_grp1.addButton(self.radio2)
        self.button_grp1.addButton(self.radio3)
        self.button_grp2.addButton(self.radio4)
        self.button_grp2.addButton(self.radio5)

        self.setStyleSheet("QRadioButton{"
                           "font-size: 30px;"
                           "font-family: Arial;"
                           "}")
        vbox = QVBoxLayout()
        vbox.addWidget(self.radio1)
        vbox.addWidget(self.radio2)
        vbox.addWidget(self.radio3)
        vbox.addWidget(self.radio4)
        vbox.addWidget(self.radio5)

        central_widget.setLayout(vbox)

        self.radio1.toggled.connect(self.radio_button_changed) #Connects the toggled signal to the radio_button_changed method
        self.radio2.toggled.connect(self.radio_button_changed)
        self.radio3.toggled.connect(self.radio_button_changed)
        self.radio4.toggled.connect(self.radio_button_changed)
        self.radio5.toggled.connect(self.radio_button_changed)

    def radio_button_changed(self):
        radio_button = self.sender() #Returns the object that sent the signal
        if radio_button.isChecked():
            print(f"You selected {radio_button.text()}") #Here radio_button.text() returns the text present on the radio button that was selected.

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
