from __future__ import annotations

from collections.abc import Callable

from scadpy.d2.shape.transformations.outline_alignments.outline_range import (
    OutlineRange,
)


def outside_alignment(offset: float = 0.0) -> Callable[[float], OutlineRange]:
    """Return a strategy placing the outline band outside the material.

    For an exterior ring the band surrounds the shape. For a hole, outside the
    material means inside the hole, so the band lies in the empty space.

    Parameters
    ----------
    offset : float, default=0.0
        Signed distance between the ring and the nearest edge of the band, going
        away from the material. With ``0`` the band is attached to the ring. A
        negative value moves the band back across the ring, so that it overlaps
        it and goes into the material.

    Returns
    -------
    Callable[[float], OutlineRange]
        A strategy for the ``strategy`` parameter of :func:`outline_shape`.

    Examples
    --------
    >>> from scadpy import outside_alignment

    >>> # a band of thickness 2 attached to the ring, going 2 away from it
    >>> outside_alignment()(2)
    OutlineRange(near=0.0, far=2.0)

    >>> # the same band, starting 3 away from the ring
    >>> outside_alignment(offset=3)(2)
    OutlineRange(near=3.0, far=5.0)

    >>> # the same band, overlapping the ring: 1 inside and 1 outside
    >>> outside_alignment(offset=-1)(2)
    OutlineRange(near=-1.0, far=1.0)
    """
    return lambda thickness: OutlineRange(
        near=float(offset), far=float(offset + thickness)
    )
