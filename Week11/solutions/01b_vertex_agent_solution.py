#! python 3
"""Shared roof joints. Wire surface, u_count, v_count, step_size and tick as Items."""
import rhinoscriptsyntax as rs


class Vertex:
    """One joint shared by every panel that touches it."""

    def __init__(self, u, v):
        self.u, self.v = u, v
        self.panels = []
        self.neighbors = []

    def point_on(self, surface):
        """Convert normalized UV to a point on the roof."""
        u, v = rs.SurfaceParameter(surface, (self.u, self.v))
        return rs.EvaluateSurface(surface, u, v)

    def uphill(self, surface):
        """Remove the normal component of world up to get an uphill tangent."""
        uv = rs.SurfaceParameter(surface, (self.u, self.v))
        normal = rs.SurfaceNormal(surface, uv)
        up = (0, 0, 1)
        return rs.VectorSubtract(up, rs.VectorScale(normal, rs.VectorDotProduct(up, normal)))

    def move(self, surface, step_size):
        """Try neighboring UVs and keep the best position for the attached panels."""
        if not self.neighbors:
            return
        u, v = self.u, self.v
        best_uv = (u, v)
        best_gap = max(panel.gap_corners(surface) for panel in self.panels)

        for neighbor in self.neighbors:
            self.u = u + step_size * (neighbor.u - u)
            self.v = v + step_size * (neighbor.v - v)
            if all(panel.keeps_shape(surface) for panel in self.panels):
                gap = max(panel.gap_corners(surface) for panel in self.panels)
                if gap < best_gap - 1e-8:
                    best_gap = gap
                    best_uv = (self.u, self.v)
        # Each trial started at (u, v). Now commit the winner for the next joint.
        self.u, self.v = best_uv


def diagonals_cross_inside(points):
    """Both diagonals must cross at least 10% of their length from either end."""
    a, b, c, d = points
    crossing = rs.LineLineIntersection((a, c), (b, d))
    if crossing is None:
        return False
    for start, end, point in [(a, c, crossing[0]), (b, d, crossing[1])]:
        limit = 0.9 * rs.Distance(start, end)
        if max(rs.Distance(start, point), rs.Distance(end, point)) > limit:
            return False
    return True


class Panel:
    """A quad holds references to the four joints in perimeter order."""

    def __init__(self, corners, surface, plane):
        self.corners = corners
        self.plane = plane
        if not self.keeps_shape(surface):
            raise ValueError("Use an open roof with a simple footprint and an unfolded starting grid.")
        for corner in corners:
            corner.panels.append(self)

    def points(self, surface):
        """Read the current 3D position of every corner."""
        return [corner.point_on(surface) for corner in self.corners]

    def gap_corners(self, roof):
        """Measure the distance from the average corner position to the roof."""
        a, b, c, d = self.points(roof)
        corner_sum = rs.PointAdd(rs.PointAdd(a, b), rs.PointAdd(c, d))
        center = rs.PointDivide(corner_sum, 4.0)
        u, v = rs.SurfaceClosestPoint(roof, center)
        return rs.Distance(center, rs.EvaluateSurface(roof, u, v))

    def nurbs(self, roof):
        """Make a bilinear NURBS panel from its four corners in perimeter order."""
        return rs.AddSrfPt(self.points(roof))

    def keeps_shape(self, surface):
        """Check the diagonal crossing on the UV grid and in the roof footprint."""
        uv = [rs.CreatePoint(c.u, c.v, 0) for c in self.corners]
        footprint = [rs.PlaneClosestPoint(self.plane, p) for p in self.points(surface)]
        return diagonals_cross_inside(uv) and diagonals_cross_inside(footprint)


# Make each joint once. Grid rows let adjacent panels look up that same object.
grid = []
agents = []
for j in range(v_count + 1):
    row = []
    for i in range(u_count + 1):
        vertex = Vertex(i / u_count, j / v_count)
        row.append(vertex)
        agents.append(vertex)
    grid.append(row)

# The three fixed grid corners define a common plane for inspecting the roof in plan.
plane = rs.PlaneFromPoints(grid[0][0].point_on(surface),
                           grid[0][-1].point_on(surface),
                           grid[-1][0].point_on(surface))

cells = []
for j in range(v_count):
    for i in range(u_count):
        corners = [grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]]
        cells.append(Panel(corners, surface, plane))

for j in range(1, v_count):
    for i in range(1, u_count):
        grid[j][i].neighbors = [grid[j][i - 1], grid[j][i + 1],
                                grid[j - 1][i], grid[j + 1][i]]

for t in range(tick):
    for vertex in agents:
        vertex.move(surface, step_size)

vertices = [vertex.point_on(surface) for vertex in agents]
panels = [cell.nurbs(surface) for cell in cells]
gaps = [cell.gap_corners(surface) for cell in cells]
uphill = [vertex.uphill(surface) for vertex in agents]
print(f"Tick {tick} | {len(vertices)} joints | {len(cells)} panels | worst gap {max(gaps):.4f}")
