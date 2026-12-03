from __future__ import annotations

from collections.abc import Callable

from scadpy.d2.shape.transformations.outline_alignments.outline_range import (
    OutlineRange,
)


def center_alignment(offset: float = 0.0) -> Callable[[float], OutlineRange]:
    """Return a strategy centering the outline band on the ring.

    Half of the thickness lies on each side of the ring. With an ``offset``, the
    band keeps its width but its center moves away from the ring.

    Parameters
    ----------
    offset : float, default=0.0
        Signed distance between the ring and the center of the band. Positive
        values move the band away from the material, negative values move it into
        the material. With ``0`` the band is centered on the ring.

    Returns
    -------
    Callable[[float], OutlineRange]
        A strategy for the ``strategy`` parameter of :func:`outline_shape`.

    Examples
    --------
    >>> from scadpy import center_alignment

    >>> # a band of thickness 2 goes from 1 inside to 1 outside
    >>> center_alignment()(2)
    OutlineRange(near=-1.0, far=1.0)

    >>> # the same band, centered 3 away from the material
    >>> center_alignment(offset=3)(2)
    OutlineRange(near=2.0, far=4.0)

    >>> # the same band, centered 3 into the material
    >>> center_alignment(offset=-3)(2)
    OutlineRange(near=-4.0, far=-2.0)
    """
    return lambda thickness: OutlineRange(
        near=offset - thickness / 2, far=offset + thickness / 2
    )
