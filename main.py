"""
Storyboard Studio Pro
Main Entry Point
"""

import sys

from PyQt6.QtWidgets import QApplication

from gui import StoryboardWindow
from theme import DARK_THEME


def main():
    app = QApplication(sys.argv)

    app.setApplicationName("Storyboard Studio Pro")

    app.setStyleSheet(DARK_THEME)

    window = StoryboardWindow()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()