import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QFileDialog, QMessageBox, QPushButton, QLabel, QLineEdit)
from PyQt6.QtCore import Qt
import os
from huffman_codec import encode_file, decode_file

class HuffmanApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Huffman Codec GUI")
        self.setGeometry(100, 100, 500, 250)

        self.file_label = QLabel("File:", self)
        self.file_label.move(30, 30)

        self.file_input = QLineEdit(self)
        self.file_input.setGeometry(80, 25, 300, 30)

        self.browse_btn = QPushButton("Browse", self)
        self.browse_btn.setGeometry(390, 25, 80, 30)
        self.browse_btn.clicked.connect(self.open_file)

        self.encode_btn = QPushButton("Encode", self)
        self.encode_btn.setGeometry(80, 80, 150, 40)
        self.encode_btn.clicked.connect(self.encode_file)

        self.decode_btn = QPushButton("Decode", self)
        self.decode_btn.setGeometry(240, 80, 150, 40)
        self.decode_btn.clicked.connect(self.decode_file)

        self.status_label = QLabel("", self)
        self.status_label.setGeometry(30, 150, 440, 50)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select file")
        if path:
            self.file_input.setText(path)

    def encode_file(self):
        file_path = self.file_input.text()
        if not os.path.isfile(file_path):
            QMessageBox.critical(self, "Error", "Invalid file path.")
            return
        try:
            output_path = encode_file(file_path)
            self.status_label.setText(f"Encoded to: {output_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def decode_file(self):
        file_path = self.file_input.text()
        if not os.path.isfile(file_path):
            QMessageBox.critical(self, "Error", "Invalid file path.")
            return
        try:
            output_path = decode_file(file_path)
            self.status_label.setText(f"Decoded to: {output_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HuffmanApp()
    window.show()
    sys.exit(app.exec())
