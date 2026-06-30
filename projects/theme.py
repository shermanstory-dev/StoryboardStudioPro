"""
Storyboard Studio Pro
Theme Manager
Version 1.0
"""

DARK_THEME = """
QMainWindow {
    background-color: #202124;
    color: white;
}

QWidget {
    background-color: #202124;
    color: white;
    font-size: 10pt;
    font-family: Segoe UI;
}

QMenuBar {
    background-color: #2b2b2b;
    color: white;
}

QMenuBar::item:selected {
    background-color: #3b82f6;
}

QMenu {
    background-color: #2b2b2b;
    color: white;
}

QMenu::item:selected {
    background-color: #3b82f6;
}

QToolBar {
    background-color: #2b2b2b;
    border: none;
    spacing: 6px;
}

QPushButton {
    background-color: #3b82f6;
    color: white;
    border-radius: 5px;
    padding: 6px;
}

QPushButton:hover {
    background-color: #2563eb;
}

QPushButton:disabled {
    background-color: #555555;
    color: #999999;
}

QStatusBar {
    background-color: #2b2b2b;
    color: white;
}
"""