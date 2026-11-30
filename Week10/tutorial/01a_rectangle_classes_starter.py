"""Fill in the classes as you work through the Week 10 checkpoints."""


# %% 1. Create and plot a Point
class Point:
    """A point in the XY plane, stored as two coordinates."""

    def __init__(self, x=0, y=0):
        """Store the x and y coordinates. Both default to zero."""
        # TODO (1): Assign x and y to self.
        pass

    def plot(self, ax, color="tab:blue", label=None):
        """Draw a dot on the Matplotlib axes ax and return None.

        color sets the dot color. label is optional text for the legend.
        """
        # TODO (1): Use ax.plot().
        pass

    def __repr__(self):
        """Return a debugging string in the form Point(x, y)."""
        # TODO (7): Return a constructor-style representation of this point.
        pass


# Try Point(3, 4) and Point(). Import matplotlib.pyplot as plt, create
# axes with plt.subplots(), and call plot() on both points.


# %% 2. Compose a Rectangle from its dimensions and one Point
class Rectangle:
    """A rectangle whose edges follow the X and Y axes."""

    sides = None  # TODO: Set the number of sides shared by all rectangles.

    def __init__(self, width, height, corner=None):
        """Store width, height, and a lower-left Point named corner.

        Keep the supplied corner by reference. If corner is None, create a
        new point at the origin.
        """
        # TODO (2): Initialize the instance attributes.
        pass

    def area(self):
        """Return width times height in square units."""
        # TODO (3): Implement area().
        pass

    def perimeter(self):
        """Return the total length of the four edges."""
        # TODO (3): Implement perimeter().
        pass

    def find_center(self):
        """Return a new Point halfway across the width and height."""
        # TODO (3): Implement find_center().
        pass

    @property
    def bounds(self):
        """Return (xmin, ymin, xmax, ymax) for the current rectangle."""
        # TODO (4): Compute the bounds.
        pass

    def scale(self, factor):
        """Multiply width and height by factor in place and return None.

        The scale is about the lower-left corner.
        """
        # TODO (4): Implement scale().
        pass

    def __str__(self):
        """Return a readable string with the dimensions and lower-left point."""
        # TODO (7): Return a readable description of this rectangle.
        pass

    def __repr__(self):
        """Return a debugging string in the form Rectangle(width, height, corner)."""
        # TODO (7): Return a constructor-style representation of this rectangle.
        pass

    def plot(self, ax, color="tab:blue", label=None):
        """Draw the outline and corner on Matplotlib axes ax and return None.

        color sets both colors. label is optional legend text for the outline.
        """
        # TODO (9): Close the outline and reuse Point.plot() for the corner.
        pass

    @classmethod
    def from_corner(cls, corner, width, height):
        """Return a new rectangle from a lower-left Point, width, and height.

        The new rectangle stores the supplied corner by reference.
        """
        # TODO (10): Create an instance from its lower-left point and size.
        pass

    @classmethod
    def from_center(cls, center, width, height):
        """Return a new rectangle from a center Point, width, and height.

        Use the center and half-dimensions to locate the new lower-left point.
        """
        # TODO (10): Reuse from_corner().
        pass

    @classmethod
    def from_bounds(cls, xmin, ymin, xmax, ymax):
        """Return a new rectangle from the left, bottom, right, and top limits."""
        # TODO (10): Convert the bounds to a lower-left point and dimensions.
        pass

    def as_centered(self):
        """Return (center_point, width, height), with a new Point for the center."""
        # TODO (10): Reuse find_center().
        pass


# Create two rectangles and compare their instance and class attributes.


# %% 3. Bind self and return a number or a new object
# Call the same area method on an instance and through the class.


# %% 4. Compute a property and change an instance
# Read bounds before and after calling scale.


# %% 5. Compare a shared corner with an independent point
# Compare a shared corner with a separately created Point(3, 4).


# %% 6. Reuse Rectangle initialization and methods
class Square(Rectangle):
    """A rectangle with equal width and height."""

    def __init__(self, side, corner=None):
        """Set both dimensions to side and store the lower-left Point corner.

        If corner is None, start at the origin with a new Point.
        """
        # TODO (6): Use the parent initializer.
        pass

    def __str__(self):
        """Return a readable string with the side length and lower-left point."""
        # TODO (8): Override the readable description for a square.
        pass

    def __repr__(self):
        """Return a debugging string in the form Square(side, corner)."""
        # TODO (8): Return a representation that uses the Square initializer's arguments.
        pass

    @classmethod
    def from_corner(cls, corner, width, height):
        """Return a new square from a lower-left Point and two dimensions.

        Use width as the side length. Raise ValueError if width and height
        differ beyond floating-point tolerance.
        """
        # TODO (10): Check the dimensions are equal and pass one side to Square.
        pass


# Call the inherited measurement methods on a square.


# %% 7. Compare the result of str, repr, and list display
# Compare str(box), repr(box), and the output of print([box]).


# %% 8. Use inherited and overridden methods in the same loop
# Loop over a rectangle and a square. Print each shape and its area.


# %% 9. Plot the rectangle and square before and after scaling
# Create two subplots with shared axes and equal aspect.
# Plot both shapes on the first axes, scale them, then plot them on the second.


# %% 10. Build the same rectangle from different inputs
# Complete the constructor methods and as_centered().
# Import isclose from math for the square's dimension check.
# Build one rectangle from a corner, then rebuild it from its center and bounds.
# Compare the bounds and plot each result with its input points marked.
