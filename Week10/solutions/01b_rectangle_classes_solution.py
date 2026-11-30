"""Completed Week 10 example. Run as a script or run the # %% cells in order."""


# %% 1. Create and plot a Point
from math import isclose


class Point:
    """A point in the XY plane, stored as two coordinates."""

    def __init__(self, x=0, y=0):
        """Store the x and y coordinates. Both default to zero."""
        self.x = x
        self.y = y

    def plot(self, ax, color="tab:blue", label=None):
        """Draw a dot on the Matplotlib axes ax and return None.

        color sets the dot color. label is optional text for the legend.
        """
        ax.plot(self.x, self.y, "o", color=color, label=label)

    def __repr__(self):
        """Return a debugging string in the form Point(x, y)."""
        return f"Point({self.x}, {self.y})"


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    corner = Point(3, 4)
    print("Point coordinates:", corner.x, corner.y)  # 3 4
    origin = Point()
    print("Default coordinates:", origin.x, origin.y)  # 0 0

    _, ax = plt.subplots(figsize=(5, 4), layout="constrained")
    corner.plot(ax, label="Point (3, 4)")
    origin.plot(ax, color="tab:orange", label="Origin (0, 0)")
    ax.set_aspect("equal")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_title("Points in the XY plane")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


# %% 2. Compose a Rectangle from its dimensions and one Point
class Rectangle:
    """A rectangle whose edges follow the X and Y axes."""

    sides = 4

    def __init__(self, width, height, corner=None):
        """Store width, height, and a lower-left Point named corner.

        Keep the supplied corner by reference. If corner is None, create a
        new point at the origin.
        """
        self.width = width
        self.height = height
        self.corner = Point() if corner is None else corner

    def area(self):
        """Return width times height in square units."""
        return self.width * self.height

    def perimeter(self):
        """Return the total length of the four edges."""
        return 2 * (self.width + self.height)

    def find_center(self):
        """Return a new Point halfway across the width and height."""
        x = self.corner.x + self.width / 2
        y = self.corner.y + self.height / 2
        return Point(x, y)

    @property
    def bounds(self):
        """Return (xmin, ymin, xmax, ymax) for the current rectangle."""
        x, y = self.corner.x, self.corner.y
        return x, y, x + self.width, y + self.height

    def scale(self, factor):
        """Multiply width and height by factor in place and return None.

        The scale is about the lower-left corner.
        """
        self.width *= factor
        self.height *= factor

    def __str__(self):
        """Return a readable string with the dimensions and lower-left point."""
        return f"Rectangle {self.width} x {self.height} at {self.corner}"

    def __repr__(self):
        """Return a debugging string in the form Rectangle(width, height, corner)."""
        return f"Rectangle({self.width!r}, {self.height!r}, {self.corner!r})"

    def plot(self, ax, color="tab:blue", label=None):
        """Draw the outline and corner on Matplotlib axes ax and return None.

        color sets both colors. label is optional legend text for the outline.
        """
        xmin, ymin, xmax, ymax = self.bounds
        xs = [xmin, xmax, xmax, xmin, xmin]
        ys = [ymin, ymin, ymax, ymax, ymin]
        ax.plot(xs, ys, color=color, label=label)
        self.corner.plot(ax, color=color)

    @classmethod
    def from_corner(cls, corner, width, height):
        """Return a new rectangle from a lower-left Point, width, and height.

        The new rectangle stores the supplied corner by reference.
        """
        return cls(width, height, corner)

    @classmethod
    def from_center(cls, center, width, height):
        """Return a new rectangle from a center Point, width, and height.

        Use the center and half-dimensions to locate the new lower-left point.
        """
        corner = Point(center.x - width / 2, center.y - height / 2)
        return cls.from_corner(corner, width, height)

    @classmethod
    def from_bounds(cls, xmin, ymin, xmax, ymax):
        """Return a new rectangle from the left, bottom, right, and top limits."""
        return cls.from_corner(Point(xmin, ymin), xmax - xmin, ymax - ymin)

    def as_centered(self):
        """Return (center_point, width, height), with a new Point for the center."""
        return self.find_center(), self.width, self.height


if __name__ == "__main__":
    box = Rectangle(6, 2, Point(3, 4))
    other = Rectangle(5, 3)
    spare = Rectangle(1, 1)

    print("Widths:", box.width, other.width)  # 6 5
    print("Sides:", Rectangle.sides, box.sides, other.sides)  # 4 4 4
    print("Share a default corner:", other.corner is spare.corner)  # False


# %% 3. Bind self and return a number or a new object
if __name__ == "__main__":
    box = Rectangle(6, 2, Point(3, 4))

    print("Area, same call via the class:", box.area(), Rectangle.area(box))
    # 12 12
    print("Perimeter:", box.perimeter())  # 16
    center = box.find_center()
    print("Center:", center.x, center.y)  # 6.0 5.0


# %% 4. Compute a property and change an instance
if __name__ == "__main__":
    box = Rectangle(6, 2, Point(3, 4))
    other = Rectangle(5, 3)

    print("Bounds before:", box.bounds)  # (3, 4, 9, 6)
    box.scale(0.5)
    print("Bounds after:", box.bounds)  # (3, 4, 6.0, 5.0)
    print("Area and perimeter after scaling:", box.area(), box.perimeter())
    # 3.0 8.0
    print("Other rectangle area:", other.area())  # 15


# %% 5. Compare a shared corner with an independent point
if __name__ == "__main__":
    shared = Point(3, 4)
    first = Rectangle(6, 2, shared)
    second = Rectangle(5, 3, shared)
    independent = Rectangle(5, 3, Point(3, 4))

    print("Shared corner:", first.corner is second.corner)  # True
    print("Share the new point:", first.corner is independent.corner)  # False
    shared.x = 5
    print("Corner x values:", first.corner.x, second.corner.x, independent.corner.x)
    # 5 5 3


# %% 6. Reuse Rectangle initialization and methods
class Square(Rectangle):
    """A rectangle with equal width and height."""

    def __init__(self, side, corner=None):
        """Set both dimensions to side and store the lower-left Point corner.

        If corner is None, start at the origin with a new Point.
        """
        super().__init__(side, side, corner)

    def __str__(self):
        """Return a readable string with the side length and lower-left point."""
        return f"Square with side {self.width} at {self.corner}"

    def __repr__(self):
        """Return a debugging string in the form Square(side, corner)."""
        return f"Square({self.width!r}, {self.corner!r})"

    @classmethod
    def from_corner(cls, corner, width, height):
        """Return a new square from a lower-left Point and two dimensions.

        Use width as the side length. Raise ValueError if width and height
        differ beyond floating-point tolerance.
        """
        if not isclose(width, height):
            raise ValueError("A square needs equal width and height.")
        return cls(width, corner)


if __name__ == "__main__":
    square = Square(4)
    print("Square area and perimeter:", square.area(), square.perimeter())  # 16 16
    print("Exact type is Rectangle:", type(square) is Rectangle)  # False
    print("Square is a Rectangle:", isinstance(square, Rectangle))  # True
    square.scale(0.5)
    print("Square sides after scaling:", square.width, square.height)  # 2.0 2.0
    print("Square area after scaling:", square.area())  # 4.0


# %% 7. Compare the result of str, repr, and list display
if __name__ == "__main__":
    corner = Point(3, 4)
    box = Rectangle(6, 2, corner)

    print(repr(corner))  # Point(3, 4)
    print([corner, Point()])  # [Point(3, 4), Point(0, 0)]
    print(str(box))  # Rectangle 6 x 2 at Point(3, 4)
    print(repr(box))  # Rectangle(6, 2, Point(3, 4))
    print([box])  # [Rectangle(6, 2, Point(3, 4))]


# %% 8. Use inherited and overridden methods in the same loop
if __name__ == "__main__":
    corner = Point(3, 4)
    shapes = [Rectangle(6, 2, corner), Square(4, corner)]

    for shape in shapes:
        print(shape, "| area:", shape.area())
    # Rectangle 6 x 2 at Point(3, 4) | area: 12
    # Square with side 4 at Point(3, 4) | area: 16
    print(shapes)  # [Rectangle(6, 2, Point(3, 4)), Square(4, Point(3, 4))]


# %% 9. Plot the rectangle and square before and after scaling
if __name__ == "__main__":
    box = Rectangle(6, 2, Point(3, 4))
    square = Square(4, Point(10, 3))
    fig, (before, after) = plt.subplots(
        1, 2, sharex=True, sharey=True, figsize=(10, 3.4), layout="constrained"
    )

    box.plot(before, label="Rectangle")
    square.plot(before, color="tab:orange", label="Square")
    before.set_title("Before scaling")

    box.scale(0.5)
    square.scale(0.5)
    box.plot(after)
    square.plot(after, color="tab:orange")
    after.set_title("After scaling by 0.5")

    for ax in (before, after):
        ax.set_aspect("equal")
        ax.grid(alpha=0.25)

    fig.supxlabel("X")
    fig.supylabel("Y")
    fig.legend(loc="outside upper center", ncols=2, frameon=False)
    plt.show()


# %% 10. Build the same rectangle from different inputs
if __name__ == "__main__":
    original = Rectangle.from_corner(Point(3, 4), 6, 2)
    center, width, height = original.as_centered()
    xmin, ymin, xmax, ymax = original.bounds

    by_center = Rectangle.from_center(center, width, height)
    by_bounds = Rectangle.from_bounds(xmin, ymin, xmax, ymax)

    print("Center and size:", center, width, height)  # Point(6.0, 5.0) 6 2
    print("Recovered lower-left:", by_center.corner)  # Point(3.0, 4.0)
    print("Same bounds:", original.bounds == by_center.bounds == by_bounds.bounds)  # True

    square = Square.from_center(center, 2, 2)
    print("Centered square:", square)  # Square with side 2 at Point(5.0, 4.0)

    fig, axes = plt.subplots(
        1, 3, sharex=True, sharey=True, figsize=(10, 3.2), layout="constrained"
    )
    views = [
        (original, "Lower-left + size", [original.corner]),
        (by_center, "Center + size", [center]),
        (by_bounds, "Bounds", [Point(xmin, ymin), Point(xmax, ymax)]),
    ]
    for ax, (shape, title, input_points) in zip(axes, views):
        shape.plot(ax)
        for point in input_points:
            point.plot(ax, color="tab:orange")
        ax.set_title(title)
        ax.set_aspect("equal")
        ax.grid(alpha=0.25)

    fig.supxlabel("X")
    fig.supylabel("Y")
    plt.show()
