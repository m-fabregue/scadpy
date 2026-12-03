from __future__ import annotations

from collections.abc import Callable

from scadpy.d2.shape.transformations.outline_alignments.outline_range import (
    OutlineRange,
)


def inside_alignment(offset: float = 0.0) -> Callable[[float], OutlineRange]:
    """Return a strategy placing the outline band inside the material.

    With the default ``offset`` the band never leaves the shape. For a hole, the
    material is around it, so the band lies around the hole.

    Parameters
    ----------
    offset : float, default=0.0
        Signed distance between the ring and the nearest edge of the band, going
        into the material. With ``0`` the band is attached to the ring. A
        negative value moves the band back across the ring, so that it overlaps
        it and leaves the shape.

    Returns
    -------
    Callable[[float], OutlineRange]
        A strategy for the ``strategy`` parameter of :func:`outline_shape`.

    Examples
    --------
    >>> from scadpy import inside_alignment

    >>> # a band of thickness 2 attached to the ring, going 2 into the material
    >>> inside_alignment()(2)
    OutlineRange(near=-2.0, far=0.0)

    >>> # the same band, starting 3 away from the ring
    >>> inside_alignment(offset=3)(2)
    OutlineRange(near=-5.0, far=-3.0)

    >>> # the same band, overlapping the ring: 1 inside and 1 outside
    >>> inside_alignment(offset=-1)(2)
    OutlineRange(near=-1.0, far=1.0)
    """
    return lambda thickness: OutlineRange(
        near=-float(offset + thickness), far=0.0 - offset
    )
