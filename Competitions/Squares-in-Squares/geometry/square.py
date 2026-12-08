import math

class Square:
    # Initialize the square using the translation vector and the rotation angle.
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle

    def get_corners(self):
        # Original corners, relative to the center
        corners = [
            (-0.5, -0.5),
            (0.5, -0.5),
            (0.5, 0.5),
            (-0.5, 0.5)
        ]

        rotated_corners = []

        cos_a = math.cos(self.angle)
        sin_a = math.sin(self.angle)

        for px, py in corners:
            # Rotate
            rx = px * cos_a - py * sin_a
            ry = px * sin_a + py * cos_a

            # Translate
            rx += self.x
            ry += self.y

            rotated_corners.append((rx, ry))

        return rotated_corners