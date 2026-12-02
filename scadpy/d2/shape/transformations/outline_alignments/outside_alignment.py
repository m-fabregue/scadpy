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
    >>> from scadpy import outside_alignment

    >>> # a band of thickness 2 attached to the ring, going 2 away from it
    >>> outside_alignment()(2)
    OutlineRange(near=0.0, far=2.0)

    >>> # the same band, starting 3 away from the ring
    >>> outside_alignment(offset=3)(2)
    OutlineRange(near=3.0, far=5.0)

    >>> outside_alignment(offset=-1)
    Traceback (most recent call last):
    ...
    ValueError: offset must be non-negative, got -1
    """
    if offset < 0:
        raise ValueError(f"offset must be non-negative, got {offset}")

    return lambda thickness: OutlineRange(
        near=float(offset), far=float(offset + thickness)
    )
