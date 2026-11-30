# W10 — Object-Oriented Programming

Build `Point`, `Rectangle`, and `Square` from scratch. Follow one example from stored attributes to methods, computed properties, inheritance, and readable object output.

## Run the tutorial

Open the [starter file](tutorial/01a_rectangle_classes_starter.py). The three
classes and method signatures are in place. Read the short description inside
each method, then replace its `pass` at the matching checkpoint. Add your checks
below the class definitions and run from the top after editing an earlier class.

Open the [solved tutorial](solutions/01b_rectangle_classes_solution.py) to
check your code. Run it as a Python 3 script or run its ten `# %%` cells in
order in VS Code with Python cell support. Use the course's `acd` Python
environment for Matplotlib. When you run the full script, close each plot
to continue to the next checkpoint.

| Checkpoint | What to check |
| --- | --- |
| 1. Create and plot a point | Create `Point(3, 4)` and `Point()`. Read their coordinates, then use `Point.plot(ax)` to draw both on the same axes. |
| 2. Class and instance attributes | Two rectangles have widths 6 and 5. Both can read the class attribute `Rectangle.sides`. Two rectangles created without a corner get separate points. |
| 3. Instance methods and `self` | `box.area()` and `Rectangle.area(box)` both return 12. The perimeter is 16 and the center is a new point at (6, 5). |
| 4. Property and mutation | Read `box.bounds` without parentheses. Call `box.scale(0.5)` and read the property again. The bounds go from (3, 4, 9, 6) to (3, 4, 6, 5). The other rectangle keeps its area of 15. |
| 5. Shared references | Give two rectangles the same corner and give a third its own point at the same coordinates. After moving the shared point, the three x coordinates are 5, 5, and 3. |
| 6. Inheritance and `super()` | Initialize `Square(4)` through the parent initializer and reuse its methods. The area and perimeter both start at 16. Uniform scaling by 0.5 gives area 4. The exact type is `Square`, and `isinstance(square, Rectangle)` is true. |
| 7. `__str__` and `__repr__` | Compare `str(box)`, `repr(box)`, and `print([box])`. The first shows a readable description, while the latter two show a constructor-style representation. |
| 8. Overriding and polymorphism | Loop over a rectangle and a square. The same `print(shape)` call uses each type's string method. Both shapes use the inherited rectangle area implementation. |
| 9. Plot with Matplotlib | Add `Rectangle.plot(ax)` and call it on a rectangle and a square. Draw them before and after `scale(0.5)` on two axes with the same scale. Both outlines shrink about their fixed corners, which are drawn by `Point.plot()`. |
| 10. Alternate constructors | Build the same rectangle with `from_corner()`, `from_center()`, and `from_bounds()`. Read back `as_centered()` and `bounds` to convert between the inputs. Check that all three rectangles have bounds (3, 4, 9, 6). |

## Independent practice

- **Measure a rectangle.** Add `area()` and `perimeter()` to your class. Check that 6 × 2 and 5 × 3 rectangles give areas of 12 and 15 and both give perimeter 16.
- **Move a rectangle.** Implement `move_rectangle()`, which updates the existing corner, and `moved_rectangle()`, which returns a rectangle with its own corner. Shift a corner from (3, 4) by (2, −1) to get (5, 3). Check with `is` that the copied corner is a different object. [Starter](exercises/01_move_rectangle.py) · [Solution](solutions/01_move_rectangle.py)
- **Extend a rectangle.** Make a `Square` that initializes equal dimensions through `super().__init__()`. Check that a square with side 4 has area and perimeter 16, then scale it by 0.5 and check its area again.

- **Convert between rectangle representations.** Start with center (−2, 3), width 8, and height 4. Read the bounds and rebuild from them. Both rectangles should have lower-left point (−6, 1).