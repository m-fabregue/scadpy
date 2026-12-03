from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scadpy import OutlineAlignment, Shape, TopologyFilter


def outline_shape(
    shape: Shape,
    thickness: float,
    strategy: OutlineAlignment | None = None,
    part_filter: TopologyFilter[Shape] | None = None,
) -> Shape:
    """
    Extract the rings of a shape as bands of a given thickness.

    Every ring (the exterior of a part and each of its holes) becomes a band that
    follows it, like a stroke along the boundary. A part with a hole gives two
    annular bands. The bands are the difference between the shape grown by the
    far edge of the band and the shape grown by its near edge, so each one keeps
    the color of its part and bands that overlap are merged. The offset uses
    mitre joins to preserve sharp corners, like :func:`grow_shape`. To outline
    only the exterior rings, outline the :func:`fill_shape` of the shape.

    Parameters
    ----------
    shape : Shape
        The input shape whose rings will be extracted.
    thickness : float
        The width of the bands, strictly positive.
    strategy : OutlineAlignment | None, optional
        The strategy placing the bands relative to each ring, measured from the
        material side: :func:`inside_alignment` puts the bands within the shape,
        :func:`center_alignment` puts half of the thickness on each side and
        :func:`outside_alignment` puts all of it outside. All three accept an
        ``offset`` to move the bands away from the rings, in either direction. If None, the bands are
        centered on the rings, like :func:`center_alignment`.
    part_filter : TopologyFilter[Shape] | None, optional
        A boolean mask selecting which parts to outline. If None, all parts are
        outlined. Unselected parts disappear from the result.

    Returns
    -------
    Shape
        A new shape made of the bands of the selected parts.

    Raises
    ------
    ValueError
        If ``thickness`` is not strictly positive.

    Examples
    --------
    >>> import numpy as np
    >>> from scadpy import (
    ...     center_alignment,
    ...     concat_shape,
    ...     inside_alignment,
    ...     outline_shape,
    ...     outside_alignment,
    ...     square,
    ... )
    >>> from scadpy.color.constants import RED

    >>> # a frame: an exterior ring and a hole, 3 units apart
    >>> frame = square(10) - square(4)

    >>> # centered by default: one annular band per ring
    >>> bands = outline_shape(shape=frame, thickness=1)
    >>> bands.bounds
    array([-5.5, -5.5,  5.5,  5.5])
    >>> bands.ring_to_part
    array([0, 0, 1, 1])
    >>> bands.ring_types
    array(['exterior', 'interior', 'exterior', 'interior'], dtype=object)

    >>> # inside: the bands never leave the original shape
    >>> outline_shape(
    ...     shape=frame, thickness=1, strategy=inside_alignment()
    ... ).bounds
    array([-5., -5.,  5.,  5.])

    >>> # outside: the bands surround the shape
    >>> outline_shape(
    ...     shape=frame, thickness=1, strategy=outside_alignment()
    ... ).bounds
    array([-6., -6.,  6.,  6.])

    >>> # offset: the band starts 2 away from the ring instead of on it
    >>> offset_band = outline_shape(
    ...     shape=frame.fill(),
    ...     thickness=1,
    ...     strategy=outside_alignment(offset=2),
    ... )
    >>> offset_band.bounds
    array([-8., -8.,  8.,  8.])

    >>> # a centered band can be moved too: here its center is 2 away from the ring
    >>> moved_band = outline_shape(
    ...     shape=frame.fill(),
    ...     thickness=1,
    ...     strategy=center_alignment(offset=2),
    ... )
    >>> moved_band.bounds
    array([-7.5, -7.5,  7.5,  7.5])

    >>> # overlapping bands are merged: 2 inside on a 3-wide frame fills it
    >>> outline_shape(
    ...     shape=frame, thickness=2, strategy=inside_alignment()
    ... ).ring_to_part
    array([0, 0])

    >>> # only the exterior ring: outline the filled shape
    >>> exterior_band = outline_shape(shape=frame.fill(), thickness=1)
    >>> exterior_band.ring_to_part
    array([0, 0])

    >>> # only some parts
    >>> two_squares = concat_shape(
    ...     shapes=[square(4), square(4).translate([10, 0])]
    ... )
    >>> outline_shape(
    ...     shape=two_squares,
    ...     thickness=1,
    ...     part_filter=np.array([True, False]),
    ... ).bounds
    array([-2.5, -2.5,  2.5,  2.5])

    >>> # each band keeps the color of its part
    >>> outline_shape(shape=frame.color(RED), thickness=1).part_colors
    array([[0.9, 0.1, 0.1, 1. ],
           [0.9, 0.1, 0.1, 1. ]])

    >>> # invalid thickness
    >>> outline_shape(shape=frame, thickness=0)
    Traceback (most recent call last):
    ...
    ValueError: thickness must be positive, got 0
    """
    from scadpy import center_alignment, grow_shape, subtract_shape

    if thickness <= 0:
        raise ValueError(f"thickness must be positive, got {thickness}")

    # growing moves exterior rings outward and holes inward, shrinking does the
    # opposite, so the difference of the two is the band along every ring
    band = (strategy or center_alignment())(thickness)

    return subtract_shape(
        to_be_subtracted=grow_shape(
            shape=shape, distance=band.far, part_filter=part_filter
        ),
        to_subtract=grow_shape(
            shape=shape, distance=band.near, part_filter=part_filter
        ),
    )
