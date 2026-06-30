"""
Storyboard Studio Pro
Grid Overlay
"""

from PyQt6.QtGui import QPen, QColor
from PyQt6.QtCore import Qt


class StoryboardGrid:

    def __init__(self):

        self.items = []

    def clear(self, scene):

        for item in self.items:
            scene.removeItem(item)

        self.items.clear()

    def draw(self, scene, width, height):

        self.clear(scene)

        pen = QPen(QColor(0,255,0,180))
        pen.setWidth(1)

        cols = 10
        rows = 10

        cell_width = width / cols
        cell_height = height / rows

        #
        # Vertical lines
        #
        for c in range(cols + 1):

            x = c * cell_width

            line = scene.addLine(
                x,
                0,
                x,
                height,
                pen
            )

            self.items.append(line)

        #
        # Horizontal lines
        #
        for r in range(rows + 1):

            y = r * cell_height

            line = scene.addLine(
                0,
                y,
                width,
                y,
                pen
            )

            self.items.append(line)