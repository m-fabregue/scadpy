from collections.abc import Callable

from scadpy.d2.shape.transformations.outline_alignments.outline_range import (
    OutlineRange,
)

type OutlineAlignment = Callable[[float], OutlineRange]
"""Strategy placing an outline band relative to a ring.

It receives the thickness of the band and returns the :class:`OutlineRange` the
band occupies. Build one with :func:`inside_alignment`, :func:`center_alignment`
or :func:`outside_alignment`.
"""
