import tkinter as tk

from domain.models import Shape


def to_screen(
    x: float,
    y: float,
    width: float,
    height: float,
    scale: float = 48.0,
) -> tuple[float, float]:
    """Convert math coordinates to canvas coordinates centered on the drawing."""
    cx = width / 2.0 - 2.0 * scale
    cy = height / 2.0 + 1.5 * scale
    return cx + x * scale, cy - y * scale


def draw_shapes(
    canvas: tk.Canvas,
    shapes: tuple[Shape, ...],
    width: float = 520.0,
    height: float = 360.0,
) -> None:
    """Clear the canvas and draw all shapes for the current step."""
    canvas.delete("all")
    scale = 48.0

    for shape in shapes:
        props = shape.props
        if shape.kind == "circle":
            cx, cy = to_screen(float(props["cx"]), float(props["cy"]), width, height, scale)
            r = float(props["r"]) * scale
            canvas.create_oval(cx - r, cy - r, cx + r, cy + r, outline="steel blue", width=2)
        elif shape.kind == "line":
            x1, y1 = to_screen(float(props["x1"]), float(props["y1"]), width, height, scale)
            x2, y2 = to_screen(float(props["x2"]), float(props["y2"]), width, height, scale)
            canvas.create_line(x1, y1, x2, y2, fill="navy", width=2)
        elif shape.kind == "arc":
            cx, cy = to_screen(float(props["cx"]), float(props["cy"]), width, height, scale)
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
            px, py = to_screen(float(props["x"]), float(props["y"]), width, height, scale)
            canvas.create_oval(px - 4, py - 4, px + 4, py + 4, fill="firebrick", outline="firebrick")
        elif shape.kind == "label":
            px, py = to_screen(float(props["x"]), float(props["y"]), width, height, scale)
            text = str(props["text"])
            canvas.create_text(px, py - 14, text=text, fill="black", font=("Arial", 11, "bold"))
