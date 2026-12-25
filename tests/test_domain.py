from dataclasses import FrozenInstanceError

import pytest

from domain.models import Item, Shape, Step


def test_item_valid_and_strips_text() -> None:
    """Check that Item stores valid fields and strips extra spaces."""
    item = Item(
        code="  I.1  ",
        title="  Equilateral triangle ",
        kind=" proposition ",
        text="  Build an equilateral triangle on a segment.  ",
        uses=(" P1 ", "P3  "),
    )

    assert item.code == "I.1"
    assert item.title == "Equilateral triangle"
    assert item.kind == "proposition"
    assert item.text == "Build an equilateral triangle on a segment."
    assert item.uses == ("P1", "P3")


def test_item_default_uses_and_postulate() -> None:
    """Check default empty uses tuple for a postulate."""
    item = Item(
        code="P1",
        title="Draw a line",
        kind="postulate",
        text="Draw a straight line from any point to any point.",
    )

    assert item.uses == ()
    assert item.kind == "postulate"


def test_item_is_frozen() -> None:
    """Ensure Item cannot be modified after creation."""
    item = Item(code="P1", title="Line", kind="postulate", text="Draw a line.")
    with pytest.raises(FrozenInstanceError):
        setattr(item, "title", "Other")


def test_item_rejects_blank_and_bad_kind() -> None:
    """Ensure Item rejects empty strings and unknown kinds."""
    with pytest.raises(ValueError, match="code"):
        Item(code="   ", title="Line", kind="postulate", text="Draw a line.")
    with pytest.raises(ValueError, match="title"):
        Item(code="P1", title="", kind="postulate", text="Draw a line.")
    with pytest.raises(ValueError, match="text"):
        Item(code="P1", title="Line", kind="postulate", text="   ")
    with pytest.raises(ValueError, match="kind"):
        Item(code="P1", title="Line", kind="lemma", text="Draw a line.")
    with pytest.raises(ValueError, match="uses entry"):
        Item(
            code="I.1",
            title="Triangle",
            kind="proposition",
            text="Build a triangle.",
            uses=("P1", "  "),
        )


def test_shape_valid_and_strips_kind() -> None:
    """Check all allowed Shape kinds and whitespace stripping."""
    point = Shape(kind=" point ", props={"x": 0.0, "y": 0.0})
    line = Shape(kind="line", props={"x1": 0, "y1": 0, "x2": 1, "y2": 1})
    circle = Shape(kind="circle", props={"cx": 0, "cy": 0, "r": 2})
    arc = Shape(kind="arc", props={"cx": 0, "cy": 0, "r": 2, "start": 0, "end": 1})
    label = Shape(kind="label", props={"x": 0, "y": 0, "text": "A"})

    assert point.kind == "point"
    assert line.kind == "line"
    assert circle.kind == "circle"
    assert arc.kind == "arc"
    assert label.kind == "label"


def test_shape_is_frozen() -> None:
    """Ensure Shape cannot be modified after creation."""
    shape = Shape(kind="point", props={"x": 1, "y": 2})
    with pytest.raises(FrozenInstanceError):
        setattr(shape, "kind", "line")


def test_shape_rejects_bad_kind_and_props() -> None:
    """Ensure Shape rejects unknown kinds and invalid props."""
    with pytest.raises(ValueError, match="kind"):
        Shape(kind="square", props={"side": 1})
    with pytest.raises(ValueError, match="kind"):
        Shape(kind="   ", props={"side": 1})
    with pytest.raises(ValueError, match="props"):
        Shape(kind="point", props={})
    with pytest.raises(ValueError, match="props"):
        Shape(kind="point", props=[])


def test_step_valid_defaults_and_frozen() -> None:
    """Check Step defaults, shapes storage, and immutability."""
    empty_step = Step(note="  Start with segment AB.  ")
    assert empty_step.note == "Start with segment AB."
    assert empty_step.shapes == ()

    shape = Shape(kind="point", props={"x": 0, "y": 0})
    step = Step(note="Mark point A.", shapes=(shape,))
    assert step.shapes == (shape,)

    with pytest.raises(FrozenInstanceError):
        setattr(step, "note", "Other")


def test_step_rejects_blank_note() -> None:
    """Ensure Step rejects a blank note."""
    with pytest.raises(ValueError, match="note"):
        Step(note="   ")
