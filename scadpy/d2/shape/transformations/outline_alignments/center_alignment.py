from __future__ import annotations

from collections.abc import Callable

from scadpy.d2.shape.transformations.outline_alignments.outline_range import (
    OutlineRange,
)


def center_alignment() -> Callable[[float], OutlineRange]:
    """Return a strategy centering the outline band on the ring.

    Half of the thickness lies on each side of the ring.

    Returns
    -------
    Callable[[float], OutlineRange]
        A strategy for the ``alignment`` parameter of :func:`outline_shape`.

    Examples
    --------
    >>> from scadpy import center_alignment

    >>> # a band of thickness 2 goes from 1 inside to 1 outside
    >>> center_alignment()(2)
    OutlineRange(near=-1.0, far=1.0)
    """
    return lambda thickness: OutlineRange(near=-thickness / 2, far=thickness / 2)
