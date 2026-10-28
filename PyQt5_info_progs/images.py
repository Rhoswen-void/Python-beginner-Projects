import os
import sys
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow

script_dir = os.path.dirname(os.path.abspath(__file__))
pic_path = os.path.join(script_dir, "nebula.png")


class MainWindow(QMainWindow):

  def __init__(self):
    super().__init__()
    self.setGeometry(700, 300, 500, 500)
    self.setWindowTitle("GUI to see IMAGES")


    # 1. Create label inside __init__ attached to self (this window)
    label = QLabel(self)
    label.setGeometry(0, 0, 250, 250)

    # 2. Load pixmap and attach to label
    pixmap = QPixmap(pic_path)
    label.setPixmap(pixmap)
    label.setScaledContents(True)

    label.setGeometry((self.width() - label.width())//2,
                      (self.height() - label.height())//2,
                      label.width(),
                      label.height())


def main():
  app = QApplication(sys.argv)
  window = MainWindow()
  window.show()
  sys.exit(app.exec_())


if __name__ == "__main__":
  main()