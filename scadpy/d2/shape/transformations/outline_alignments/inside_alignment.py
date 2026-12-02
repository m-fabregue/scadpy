from __future__ import annotations

from collections.abc import Callable

from scadpy.d2.shape.transformations.outline_alignments.outline_range import (
    OutlineRange,
)


def inside_alignment(offset: float = 0.0) -> Callable[[float], OutlineRange]:
    """Return a strategy placing the outline band inside the material.

    The band never leaves the shape. For a hole, the material is around it, so
    the band lies around the hole.

    Parameters
    ----------
    offset : float, default=0.0
        Distance between the ring and the nearest edge of the band. With ``0``
        the band is attached to the ring.

    Returns
    -------
    Callable[[float], OutlineRange]
        A strategy for the ``alignment`` parameter of :func:`outline_shape`.

    Raises
    ------
    ValueError
        If ``offset`` is negative.

    Examples
    --------
    >>> from scadpy import inside_alignment

    >>> # a band of thickness 2 attached to the ring, going 2 into the material
    >>> inside_alignment()(2)
    OutlineRange(near=-2.0, far=0.0)

    >>> # the same band, starting 3 away from the ring
    >>> inside_alignment(offset=3)(2)
    OutlineRange(near=-5.0, far=-3.0)

    >>> inside_alignment(offset=-1)
    Traceback (most recent call last):
    ...
    ValueError: offset must be non-negative, got -1
    """
    if offset < 0:
        raise ValueError(f"offset must be non-negative, got {offset}")

    return lambda thickness: OutlineRange(
        near=-float(offset + thickness), far=0.0 - offset
    )
