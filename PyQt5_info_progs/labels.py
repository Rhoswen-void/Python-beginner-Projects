import sys
from PyQt5.QtWidgets import QMainWindow,QApplication,QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("COOL GUI")
        self.setGeometry(700,300,700,500)

        #Labels the main window and works with text
        label = QLabel("Hello Guys!!",self)
        label.setFont(QFont("Comic Sans",30))
        label.setGeometry(0,0,700,100)
        label.setStyleSheet("color: #5e2eb8;"     #gives properties similar to CSS
                            "background-color: #faef8c;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;")

        #label.setAlignment(Qt.AlignTop) #vertically top
        #label.setAlignment(Qt.AlignBottom) #vertically bottom
        #label.setAlignment(Qt.AlignVCenter) #vertically center
        #label.setAlignment(Qt.AlignRight) #horizontally right
        #label.setAlignment(Qt.AlignLeft) #horizontally left
        #label.setAlignment(Qt.AlignHCenter) #horizontally center

        #Combinations of Alignments
        #label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)
        #label.setAlignment (Qt.AlignHCenter | Qt.AlignBottom)
        #label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)
        label.setAlignment(Qt.AlignCenter)


def main():
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())

if __name__ == "__main__":
    main()