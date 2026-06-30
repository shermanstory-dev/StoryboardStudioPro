"""
Storyboard Studio Pro
Main Window
"""

from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QFileDialog,
    QGraphicsScene,
    QStatusBar,
)

from PyQt6.QtGui import (
    QAction,
    QPixmap,
)

from PyQt6.QtCore import Qt

from image_view import ImageView


class StoryboardWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.currentImage = None
        self.pixmapItem = None

        self.setWindowTitle("Storyboard Studio Pro")
        self.resize(1600, 900)

        self.buildUI()

    def buildUI(self):

        # Graphics Scene
        self.scene = QGraphicsScene()

        # Custom Image Viewer
        self.view = ImageView(self.scene)

        # Buttons
        self.openButton = QPushButton("Open Storyboard")
        self.fitButton = QPushButton("Fit Image")
        self.detectButton = QPushButton("Detect Panels")
        self.exportButton = QPushButton("Export")

        self.detectButton.setEnabled(False)
        self.exportButton.setEnabled(False)

        # Button Connections
        self.openButton.clicked.connect(self.openImage)
        self.fitButton.clicked.connect(self.fitImage)
        self.detectButton.clicked.connect(self.detectPanels)
        self.exportButton.clicked.connect(self.exportPanels)
        
        # Top Button Bar
        buttonLayout = QHBoxLayout()
        buttonLayout.addWidget(self.openButton)
        buttonLayout.addWidget(self.fitButton)
        buttonLayout.addWidget(self.detectButton)
        buttonLayout.addWidget(self.exportButton)

        # Main Layout
        layout = QVBoxLayout()
        layout.addLayout(buttonLayout)
        layout.addWidget(self.view)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)

        # Status Bar
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage("Ready")

        # Build Menus
        self.createMenus()

    def createMenus(self):

        fileMenu = self.menuBar().addMenu("&File")

        openAction = QAction("Open Storyboard", self)
        openAction.triggered.connect(self.openImage)
        fileMenu.addAction(openAction)

        fileMenu.addSeparator()

        exitAction = QAction("Exit", self)
        exitAction.triggered.connect(self.close)
        fileMenu.addAction(exitAction)

    def openImage(self):

        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open Storyboard",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )

        if not filename:
            return

        self.currentImage = filename

        self.scene.clear()

        pixmap = QPixmap(filename)

        self.pixmapItem = self.scene.addPixmap(pixmap)

        self.fitImage()

        self.detectButton.setEnabled(True)
        self.exportButton.setEnabled(True)

        self.status.showMessage(f"Loaded: {filename}")

    def fitImage(self):

        if self.pixmapItem is None:
            return

        self.view.resetTransform()
        self.view.zoom = 1.0

        self.view.fitInView(
            self.pixmapItem,
            Qt.AspectRatioMode.KeepAspectRatio
        )   
    def showGrid(self):

        if self.pixmapItem is None:
            return

        if not hasattr(self, "grid"):
            from grid import StoryboardGrid
            self.grid = StoryboardGrid()

        rect = self.pixmapItem.boundingRect()

        self.grid.draw(
            self.scene,
            rect.width(),
            rect.height()
        )

        self.status.showMessage("Grid Generated")

    def detectPanels(self):
        self.showGrid()

    def exportPanels(self):
        self.status.showMessage(
            "Export coming soon..."
        )        