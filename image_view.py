"""
Storyboard Studio Pro
Image Viewer
"""

from PyQt6.QtWidgets import QGraphicsView
from PyQt6.QtCore import Qt


class ImageView(QGraphicsView):

    def __init__(self, scene):
        super().__init__(scene)

        self.zoom = 1.0

        self.setRenderHints(
            self.renderHints()
        )

        self.setDragMode(
            QGraphicsView.DragMode.ScrollHandDrag
        )

        self.setTransformationAnchor(
            QGraphicsView.ViewportAnchor.AnchorUnderMouse
        )

        self.setResizeAnchor(
            QGraphicsView.ViewportAnchor.AnchorUnderMouse
        )

    def wheelEvent(self, event):

        if event.angleDelta().y() > 0:
            factor = 1.15
        else:
            factor = 1 / 1.15

        new_zoom = self.zoom * factor

        # Prevent excessive zooming
        if new_zoom < 0.10:
            return

        if new_zoom > 30:
            return

        self.zoom = new_zoom

        self.scale(factor, factor)

    def mouseDoubleClickEvent(self, event):

        # Placeholder for Fit Image.
        # We'll connect this to gui.py later.

        super().mouseDoubleClickEvent(event)