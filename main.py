import sys
import time
import pyautogui
import textwrap
from PyQt5 import QtWidgets
from QtGui import Ui_MainWindow   # import class giao diện từ QtGui.py
import os

class MyApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MyApp, self).__init__()
        self.setupUi(self)

        # kết nối nút
        self.start.clicked.connect(self.run_script)
        self.stop.clicked.connect(self.stop_script)

    def stop_script(self):
        os.system('taskkill /f /im main.exe')

    def run_script(self):
        # lấy text từ QTextEdit
        text = self.text.toPlainText()
        text = text.replace("\r\n", "\n").replace("\r", "\n").strip()

        # Chuẩn hóa indent (xóa thụt sâu dư thừa)
        text = textwrap.dedent(text)

        # lấy giá trị thời gian
        timecc = int(self.timec.toPlainText().strip())
        timett = float(self.timet.toPlainText().strip())

        QtWidgets.QMessageBox.information(
            self, "Info", f"Bạn có {timecc} giây để focus vào chỗ cần paste..."
        )
        time.sleep(timecc)

        pyautogui.write(text, interval=timett)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
