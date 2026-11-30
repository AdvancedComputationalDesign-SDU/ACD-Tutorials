"""Move a rectangle in place, then return a moved copy from fresh state."""


class Point:
    """A point in the XY plane, stored as two coordinates."""

    def __init__(self, x, y):
        """Store the supplied x and y coordinates."""
        self.x = x
        self.y = y


class Rectangle:
    """A rectangle whose edges follow the X and Y axes."""

    def __init__(self, width, height, corner):
        """Store width, height, and the supplied lower-left Point corner."""
        self.width = width
        self.height = height
        self.corner = corner


def move_rectangle(rectangle, dx, dy):
    """Shift rectangle.corner by dx along X and dy along Y. Return None."""
    # TODO: Update the coordinates on rectangle.corner in place.
    pass


def moved_rectangle(rectangle, dx, dy):
    """Return a new rectangle with the same dimensions.

    Shift its new corner by dx along X and dy along Y.
    """
    # TODO: Create a new Point, then use it as the corner of a new Rectangle.
    pass


if __name__ == "__main__":
    first = Rectangle(6, 2, Point(3, 4))
    move_rectangle(first, 2, -1)
    print("Moved original:", (first.corner.x, first.corner.y))  # Expect (5, 3)

    second = Rectangle(6, 2, Point(3, 4))
    copy = moved_rectangle(second, 2, -1)
    if copy is not None:
        print("Moved copy:", (copy.corner.x, copy.corner.y))  # Expect (5, 3)
        print("Same corner object:", copy.corner is second.corner)  # Expect False
    print("Second original:", (second.corner.x, second.corner.y))  # Expect (3, 4)
