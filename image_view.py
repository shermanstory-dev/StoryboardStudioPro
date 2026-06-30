from PyQt6.QtWidgets import QGraphicsView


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