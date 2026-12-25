import tkinter as tk
from types import SimpleNamespace

import pytest

from application.graph import Graph
from domain.models import Shape
import ui.app as app_module
from ui.app import EuclidApp, main
from ui.draw import _shape_bounds, draw_shapes


class FakeCanvas:
    """Minimal canvas double that records drawing calls."""

    def __init__(self, width: int = 0, height: int = 0) -> None:
        """Create a fake canvas with optional reported size."""
        self.width = width
        self.height = height
        self.calls: list[tuple[str, tuple[object, ...], dict[str, object]]] = []

    def delete(self, tag: str) -> None:
        """Record a delete call."""
        self.calls.append(("delete", (tag,), {}))

    def winfo_width(self) -> int:
        """Return the fake canvas width."""
        return self.width

    def winfo_height(self) -> int:
        """Return the fake canvas height."""
        return self.height

    def create_oval(self, *args: object, **kwargs: object) -> None:
        """Record an oval call."""
        self.calls.append(("oval", args, kwargs))

    def create_line(self, *args: object, **kwargs: object) -> None:
        """Record a line call."""
        self.calls.append(("line", args, kwargs))

    def create_arc(self, *args: object, **kwargs: object) -> None:
        """Record an arc call."""
        self.calls.append(("arc", args, kwargs))

    def create_text(self, *args: object, **kwargs: object) -> None:
        """Record a text call."""
        self.calls.append(("text", args, kwargs))


def test_shape_bounds_all_kinds() -> None:
    """Check bounding boxes for circle, arc, line, point, and label."""
    assert _shape_bounds(Shape("circle", {"cx": 1.0, "cy": 2.0, "r": 3.0})) == (-2.0, 4.0, -1.0, 5.0)
    assert _shape_bounds(Shape("arc", {"cx": 0.0, "cy": 0.0, "r": 2.0, "start": 0, "end": 90})) == (-2.0, 2.0, -2.0, 2.0)
    assert _shape_bounds(Shape("line", {"x1": 4.0, "y1": 5.0, "x2": 1.0, "y2": 2.0})) == (1.0, 4.0, 2.0, 5.0)
    assert _shape_bounds(Shape("point", {"x": 3.0, "y": -1.0})) == (3.0, 3.0, -1.0, -1.0)
    assert _shape_bounds(Shape("label", {"x": 2.0, "y": 4.0, "text": "A"})) == (2.0, 2.0, 4.0, 4.0)


def test_draw_shapes_empty_and_all_kinds() -> None:
    """Verify empty drawing clears only and all shapes render cleanly."""
    empty_canvas = FakeCanvas()
    draw_shapes(empty_canvas, ())
    assert empty_canvas.calls == [("delete", ("all",), {})]

    canvas = FakeCanvas(width=600, height=400)
    shapes = (
        Shape("circle", {"cx": 0.0, "cy": 0.0, "r": 2.0}),
        Shape("line", {"x1": -2.0, "y1": 0.0, "x2": 2.0, "y2": 0.0}),
        Shape("arc", {"cx": 0.0, "cy": 0.0, "r": 1.0, "start": 0.0, "end": 90.0}),
        Shape("point", {"x": 0.0, "y": 0.0}),
        Shape("label", {"x": 0.0, "y": 0.0, "text": "O"}),
    )
    draw_shapes(canvas, shapes)

    kinds = [call[0] for call in canvas.calls]
    assert kinds == ["delete", "oval", "line", "arc", "oval", "text"]


def test_draw_shapes_uses_default_size_when_unmapped() -> None:
    """Use fallback dimensions when canvas reports zero size."""
    canvas = FakeCanvas(width=0, height=0)
    draw_shapes(canvas, (Shape("point", {"x": 1.0, "y": 2.0}),))
    assert [call[0] for call in canvas.calls] == ["delete", "oval"]


def test_app_navigation_and_selection(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify selecting items, stepping forward/back, and invoking callbacks."""
    root = tk.Tk()
    root.withdraw()
    try:
        app = EuclidApp(root)
        assert app.current_code == app.order[0]

        app.prev_step()
        assert app.step_index == 0

        app.item_buttons["I.1"].invoke()
        assert app.current_code == "I.1"
        assert app.step_index == 0

        for _ in range(10):
            app.next_step()
        assert app.step_index == len(app.steps_by_code["I.1"]) - 1

        app.prev_step()
        assert app.step_index == len(app.steps_by_code["I.1"]) - 2

        app.redraw_current()
        event = SimpleNamespace(delta=120)
        app.bind_mousewheel(event)
        app.on_mousewheel(event)
        app.unbind_mousewheel(event)

        app.current_code = ""
        app.redraw_current()

        app.current_code = "P1"
        app.steps_by_code = {}
        app.show_step()
        assert app.step_label.cget("text") == "Step 0 / 0"
        app.redraw_current()

        called = {"loop": False}

        def fake_loop() -> None:
            """Record that mainloop was invoked."""
            called["loop"] = True

        monkeypatch.setattr(root, "mainloop", fake_loop)
        app.run()
        assert called["loop"] is True
    finally:
        root.destroy()


def test_app_with_empty_graph(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify app starts cleanly even when the graph has no items."""
    root = tk.Tk()
    root.withdraw()
    try:
        monkeypatch.setattr(app_module, "build_graph", Graph)
        app = EuclidApp(root)
        assert app.current_code == ""
        assert app.item_buttons == {}
    finally:
        root.destroy()


def test_main_launches_app(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify ui.app.main creates a window, builds EuclidApp, and runs it."""
    root = tk.Tk()
    root.withdraw()
    ran = {"ok": False}

    def fake_run(self: EuclidApp) -> None:
        """Record that EuclidApp.run was called."""
        ran["ok"] = True

    try:
        monkeypatch.setattr(app_module.tk, "Tk", lambda: root)
        monkeypatch.setattr(EuclidApp, "run", fake_run)
        main()
        assert ran["ok"] is True
    finally:
        root.destroy()
