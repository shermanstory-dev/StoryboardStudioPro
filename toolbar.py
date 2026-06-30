"""
Storyboard Studio Pro
Toolbar Manager
"""

from PyQt6.QtGui import QAction


class ToolbarManager:

    def __init__(self, window):
        self.window = window

    def build(self):

        toolbar = self.window.addToolBar("Main Toolbar")
        toolbar.setMovable(False)

        # Open Storyboard
        self.openAction = QAction("📂 Open", self.window)
        self.openAction.triggered.connect(self.window.openImage)
        toolbar.addAction(self.openAction)

        # Fit Image
        self.fitAction = QAction("🔍 Fit", self.window)
        self.fitAction.triggered.connect(self.window.fitImage)
        toolbar.addAction(self.fitAction)

        toolbar.addSeparator()

        # Generate Grid
        self.gridAction = QAction("🟩 Grid", self.window)
        self.gridAction.triggered.connect(self.window.showGrid)
        toolbar.addAction(self.gridAction)

        toolbar.addSeparator()

        # Detect
        self.detectAction = QAction("🤖 Detect", self.window)
        self.detectAction.triggered.connect(self.window.detectPanels)
        toolbar.addAction(self.detectAction)

        # Export
        self.exportAction = QAction("📦 Export", self.window)
        self.exportAction.triggered.connect(self.window.exportPanels)
        toolbar.addAction(self.exportAction)

        return toolbar