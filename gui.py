from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel,
    QPushButton,
    QFileDialog,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGraphicsView,
    QGraphicsScene,
    QStatusBar,
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt


class ImageView(QGraphicsView):
    def __init__(self, scene):
        super().__init__(scene)

        self.zoom = 1.0

        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)

        self.setTransformationAnchor(
            QGraphicsView.ViewportAnchor.AnchorUnderMouse
        )

        self.setResizeAnchor(
            QGraphicsView.ViewportAnchor.AnchorUnderMouse
        )

    def wheelEvent(self, event):
        if event.angleDelta().y() > 0:
            factor = 1.15
            self.zoom *= factor
        else:
            factor = 0.87
            self.zoom *= factor

        self.scale(factor, factor)


class StoryboardWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Storyboard Cropper Pro")
        self.resize(1400, 900)

        self.scene = QGraphicsScene()
        self.view = QGraphicsView(self.scene)

        self.openButton = QPushButton("Open Storyboard")
        self.detectButton = QPushButton("Detect Panels")
        self.exportButton = QPushButton("Export")

        self.detectButton.setEnabled(False)
        self.exportButton.setEnabled(False)

        self.openButton.clicked.connect(self.openImage)

        buttonLayout = QHBoxLayout()
        buttonLayout.addWidget(self.openButton)
        buttonLayout.addWidget(self.detectButton)
        buttonLayout.addWidget(self.exportButton)

        layout = QVBoxLayout()
        layout.addLayout(buttonLayout)
        layout.addWidget(self.view)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

        self.pixmapItem = None

    def openImage(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open Storyboard",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )

        if not filename:
            return

        self.scene.clear()

        pix = QPixmap(filename)

        self.pixmapItem = self.scene.addPixmap(pix)

        self.view.fitInView(
            self.pixmapItem,
            Qt.AspectRatioMode.KeepAspectRatio
        )

        self.detectButton.setEnabled(True)
        self.exportButton.setEnabled(True)

        self.status.showMessage(filename)     