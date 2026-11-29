from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scadpy import Shape


def map_shape_to_svg(shape: Shape) -> str:
    """Export a shape to an SVG string.

    The SVG Y axis points downwards, so Y coordinates are negated to keep the
    drawing upright.

    Parameters
    ----------
    shape : Shape
        The shape to export.

    Returns
    -------
    str
        A self-contained SVG document as a string, with one ``<path>`` per part.
        Holes are subpaths of their part, left empty by the even-odd fill rule.

    Examples
    --------
    >>> from scadpy import circle, map_shape_to_svg
    >>> svg = map_shape_to_svg(circle(2) - circle(1))
    >>> svg.count("<path"), svg.count("M"), 'fill-rule="evenodd"' in svg
    (1, 2, True)

    A shape above the X axis has negative SVG Y coordinates:

    >>> from scadpy import square
    >>> 'viewBox="0.0 -3.0 2.0 2.0"' in map_shape_to_svg(square(2).translate([1, 2]))
    True

    """
    if not shape._parts:
        return '<svg xmlns="http://www.w3.org/2000/svg"/>'

    paths: list[str] = []
    for part in shape._parts:
        rings = [part.geometry.exterior, *part.geometry.interiors]
        # the last coordinate repeats the first one, "Z" closes the ring instead
        path_data = " ".join(
            "M " + " L ".join(f"{x},{-y}" for x, y, *_ in ring.coords[:-1]) + " Z"
            for ring in rings
        )
        paths.append(f'<path fill-rule="evenodd" d="{path_data}"/>')

    x_min, y_min, x_max, y_max = shape.bounds

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="{x_min} {-y_max} {x_max - x_min} {y_max - y_min}">',
            *paths,
            "</svg>",
        ]
    )
