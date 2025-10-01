
import sys
import qdarkstyle
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from ui.main_window import MainWindow

def main():
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName('Video Designer')
    app.setOrganizationName('Video Designer')

    # Apply dark stylesheet
    app.setStyle('Fusion')
    app.setStyleSheet(qdarkstyle.load_stylesheet())

    # Create and show main window
    window = MainWindow()
    window.show()

    # Start event loop
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
