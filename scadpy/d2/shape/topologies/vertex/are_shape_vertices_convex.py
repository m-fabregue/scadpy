from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from numpy.typing import NDArray

if TYPE_CHECKING:
    from scadpy.d2.shape import Shape


def are_shape_vertices_convex(
    shape: Shape,
) -> NDArray[np.bool_]:
    """
    For each vertex in the shape, return whether it is convex.

    A vertex is convex if the material forms an angle below 180 degrees there.
    Exterior rings are counter-clockwise and interior rings clockwise, so a
    left turn is convex on every ring: the corners of a hole are concave.

    Use :func:`get_shape_vertex_angles` to get the magnitude of the turning
    angle independently of convexity.

    Parameters
    ----------
    shape : Shape
        The shape to extract vertex convexity from.

    Returns
    -------
    NDArray[np.bool_]
        1D boolean array of shape (n_vertices,). True if convex, False if concave.

    Examples
    --------
    >>> from scadpy import are_shape_vertices_convex, square

    >>> # a frame: the 4 outer corners are convex, the 4 corners of the hole are concave
    >>> frame = square(6) - square(2)
    >>> are_shape_vertices_convex(frame)
    array([ True,  True,  True,  True, False, False, False, False])
    """
    vertex_neighborhoods = shape.vertex_to_neighbor_vertex
    coords = shape.vertex_coordinates

    if len(vertex_neighborhoods) == 0:
        return np.empty(0, dtype=np.bool_)

    prev_coords = coords[vertex_neighborhoods[:, 0]]
    curr_coords = coords
    next_coords = coords[vertex_neighborhoods[:, 1]]

    v_in = curr_coords - prev_coords
    v_out = next_coords - curr_coords

    # 2D cross product: positive = left turn (convex on CCW ring)
    cross = v_in[:, 0] * v_out[:, 1] - v_in[:, 1] * v_out[:, 0]

    is_convex = cross > 0

    return is_convex
