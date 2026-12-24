import tkinter as tk

from domain.models import Shape


def _shape_bounds(shape: Shape) -> tuple[float, float, float, float]:
    """Return min_x, max_x, min_y, max_y for a shape."""
    props = shape.props
    if shape.kind == "circle" or shape.kind == "arc":
        cx = float(props["cx"])
        cy = float(props["cy"])
        r = float(props["r"])
        return cx - r, cx + r, cy - r, cy + r
    if shape.kind == "line":
        x1 = float(props["x1"])
        y1 = float(props["y1"])
        x2 = float(props["x2"])
        y2 = float(props["y2"])
        return min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
    x = float(props["x"])
    y = float(props["y"])
    return x, x, y, y


def draw_shapes(
    canvas: tk.Canvas,
    shapes: tuple[Shape, ...],
    width: float = 520.0,
    height: float = 360.0,
) -> None:
    """Clear the canvas and draw all shapes centered inside it."""
    canvas.delete("all")
    if not shapes:
        return

    actual_w = canvas.winfo_width()
    actual_h = canvas.winfo_height()
    draw_w = float(actual_w) if actual_w > 1 else width
    draw_h = float(actual_h) if actual_h > 1 else height

    xs_min = []
    xs_max = []
    ys_min = []
    ys_max = []
    for shape in shapes:
        x0, x1, y0, y1 = _shape_bounds(shape)
        xs_min.append(x0)
        xs_max.append(x1)
        ys_min.append(y0)
        ys_max.append(y1)

    min_x = min(xs_min)
    max_x = max(xs_max)
    min_y = min(ys_min)
    max_y = max(ys_max)

    span_x = max(max_x - min_x, 1.0)
    span_y = max(max_y - min_y, 1.0)
    pad = 36.0
    avail_w = max(draw_w - 2.0 * pad, 80.0)
    avail_h = max(draw_h - 2.0 * pad, 80.0)
    scale = min(avail_w / span_x, avail_h / span_y)

    mid_x = (min_x + max_x) / 2.0
    mid_y = (min_y + max_y) / 2.0
    center_sx = draw_w / 2.0
    center_sy = draw_h / 2.0

    def to_screen(mx: float, my: float) -> tuple[float, float]:
        """Convert math coordinates to screen coordinates."""
        return center_sx + (mx - mid_x) * scale, center_sy - (my - mid_y) * scale

    for shape in shapes:
        props = shape.props
        if shape.kind == "circle":
            cx, cy = to_screen(float(props["cx"]), float(props["cy"]))
            r = float(props["r"]) * scale
            canvas.create_oval(cx - r, cy - r, cx + r, cy + r, outline="steel blue", width=2)
        elif shape.kind == "line":
            x1, y1 = to_screen(float(props["x1"]), float(props["y1"]))
            x2, y2 = to_screen(float(props["x2"]), float(props["y2"]))
            canvas.create_line(x1, y1, x2, y2, fill="navy", width=2)
        elif shape.kind == "arc":
            cx, cy = to_screen(float(props["cx"]), float(props["cy"]))
            r = float(props["r"]) * scale
            start = float(props["start"])
            extent = float(props["end"]) - start
            canvas.create_arc(
                cx - r,
                cy - r,
                cx + r,
                cy + r,
                start=start,
                extent=extent,
                style=tk.ARC,
                outline="steel blue",
                width=2,
            )
        elif shape.kind == "point":
            px, py = to_screen(float(props["x"]), float(props["y"]))
            canvas.create_oval(px - 4, py - 4, px + 4, py + 4, fill="firebrick", outline="firebrick")
        elif shape.kind == "label":
            px, py = to_screen(float(props["x"]), float(props["y"]))
            text = str(props["text"])
            canvas.create_text(px, py - 14, text=text, fill="black", font=("Arial", 11, "bold"))