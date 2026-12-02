from dataclasses import dataclass


@dataclass(frozen=True)
class OutlineRange:
    """Signed distances from a ring between which an outline band lies.

    Distances are measured from the ring along its normal, and are positive away
    from the material of the shape: for an exterior ring they point outward, for
    a hole they point into the hole.

    Parameters
    ----------
    near : float
        Distance of the edge of the band closest to the material side.
    far : float
        Distance of the edge of the band farthest from the material side.

    Examples
    --------
    >>> from scadpy import OutlineRange

    >>> # a band that goes from 1 inside the material to 2 outside
    >>> OutlineRange(near=-1.0, far=2.0)
    OutlineRange(near=-1.0, far=2.0)
    """

    near: float
    far: float
