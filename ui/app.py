import tkinter as tk

from application.euclid_data import build_graph, build_steps
from ui.draw import draw_shapes


class EuclidApp:
    """Final desktop window for browsing Euclid items and proof steps."""

    def __init__(self, root: tk.Tk) -> None:
        """Build the layout, load the graph, and show the first item."""
        self.root = root
        self.root.title("Euclid's Elements")
        self.root.geometry("920x640")
        self.root.minsize(760, 520)

        self.graph = build_graph()
        self.steps_by_code = build_steps()
        self.levels = self.graph.levels()
        self.order = self.graph.order()

        self.current_code = ""
        self.step_index = 0
        self.item_buttons: dict[str, tk.Button] = {}

        self.build_header()
        self.build_footer()
        self.build_body()

        if self.order:
            self.select_item(self.order[0])

    def build_header(self) -> None:
        """Create the fixed top header bar."""
        header = tk.Frame(self.root, bg="navy", height=52)
        header.pack(side=tk.TOP, fill=tk.X)
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="Interactive Euclid's Elements",
            bg="navy",
            fg="white",
            font=("Arial", 15, "bold"),
        )
        title.pack(side=tk.LEFT, padx=16)

    def build_footer(self) -> None:
        """Create the fixed bottom footer bar."""
        footer = tk.Frame(self.root, bg="gainsboro", height=32)
        footer.pack(side=tk.BOTTOM, fill=tk.X)
        footer.pack_propagate(False)

        self.footer_label = tk.Label(
            footer,
            text="Ready",
            bg="gainsboro",
            fg="black",
            font=("Arial", 9),
        )
        self.footer_label.pack(side=tk.LEFT, padx=12)

    def build_body(self) -> None:
        """Create the left scrollable panel and the right main panel."""
        body = tk.Frame(self.root, bg="white")
        body.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.build_left_panel(body)
        self.build_right_panel(body)

    def build_left_panel(self, parent: tk.Frame) -> None:
        """Create the left column with a scrollable item list and a sub-footer."""
        left = tk.Frame(parent, bg="whitesmoke", width=250)
        left.pack(side=tk.LEFT, fill=tk.Y)
        left.pack_propagate(False)

        tk.Label(
            left,
            text="Items",
            bg="whitesmoke",
            fg="black",
            font=("Arial", 11, "bold"),
            anchor="w",
        ).pack(side=tk.TOP, fill=tk.X, padx=12, pady=(10, 6))

        sub_footer = tk.Frame(left, bg="lightgray", height=28)
        sub_footer.pack(side=tk.BOTTOM, fill=tk.X)
        sub_footer.pack_propagate(False)

        self.sub_footer_label = tk.Label(
            sub_footer,
            text=f"{len(self.order)} items",
            bg="lightgray",
            fg="black",
            font=("Arial", 9),
        )
        self.sub_footer_label.pack(side=tk.LEFT, padx=10)

        list_wrap = tk.Frame(left, bg="whitesmoke")
        list_wrap.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.list_canvas = tk.Canvas(list_wrap, bg="whitesmoke", highlightthickness=0)
        scrollbar = tk.Scrollbar(list_wrap, orient=tk.VERTICAL, command=self.list_canvas.yview)
        list_frame = tk.Frame(self.list_canvas, bg="whitesmoke")

        list_frame.bind(
            "<Configure>",
            lambda _event: self.list_canvas.configure(scrollregion=self.list_canvas.bbox("all")),
        )
        self.list_canvas.create_window((0, 0), window=list_frame, anchor="nw", width=230)
        self.list_canvas.configure(yscrollcommand=scrollbar.set)

        self.list_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.list_canvas.bind("<Enter>", self.bind_mousewheel)
        self.list_canvas.bind("<Leave>", self.unbind_mousewheel)

        for code in self.order:
            item = self.graph.get(code)
            level = self.levels[code]
            uses_text = ", ".join(item.uses) if item.uses else "none"
            label_text = f"{item.code} - {item.title}\nLevel {level} | Uses: {uses_text}"
            btn = tk.Button(
                list_frame,
                text=label_text,
                anchor="w",
                justify=tk.LEFT,
                relief=tk.GROOVE,
                bg="white",
                fg="black",
                font=("Arial", 9),
                padx=8,
                pady=6,
                command=lambda c=code: self.select_item(c),
            )
            btn.pack(fill=tk.X, padx=8, pady=4)
            self.item_buttons[code] = btn

    def bind_mousewheel(self, _event: tk.Event) -> None:
        """Enable mouse wheel scrolling inside the left list."""
        self.list_canvas.bind_all("<MouseWheel>", self.on_mousewheel)

    def unbind_mousewheel(self, _event: tk.Event) -> None:
        """Disable mouse wheel scrolling outside the left list."""
        self.list_canvas.unbind_all("<MouseWheel>")

    def on_mousewheel(self, event: tk.Event) -> None:
        """Scroll the left item list vertically."""
        self.list_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def build_right_panel(self, parent: tk.Frame) -> None:
        """Create the main right area for item details, drawing canvas, and controls."""
        right = tk.Frame(parent, bg="white", padx=18, pady=14)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.item_title = tk.Label(
            right,
            text="",
            bg="white",
            fg="navy",
            font=("Arial", 14, "bold"),
            anchor="w",
        )
        self.item_title.pack(fill=tk.X)

        self.item_meta = tk.Label(
            right,
            text="",
            bg="white",
            fg="dim gray",
            font=("Arial", 9),
            anchor="w",
        )
        self.item_meta.pack(fill=tk.X, pady=(2, 6))

        self.item_text = tk.Label(
            right,
            text="",
            bg="white",
            fg="black",
            font=("Arial", 10),
            anchor="w",
            justify=tk.LEFT,
            wraplength=560,
        )
        self.item_text.pack(fill=tk.X, pady=(0, 10))

        self.canvas = tk.Canvas(
            right,
            bg="white",
            highlightthickness=1,
            highlightbackground="slate gray",
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", lambda _event: self.redraw_current())

        self.step_note = tk.Label(
            right,
            text="",
            bg="white",
            fg="black",
            font=("Arial", 10),
            anchor="w",
            justify=tk.LEFT,
            wraplength=560,
        )
        self.step_note.pack(fill=tk.X, pady=(10, 8))

        controls = tk.Frame(right, bg="white")
        controls.pack(fill=tk.X)

        self.prev_button = tk.Button(controls, text="Previous Step", command=self.prev_step)
        self.prev_button.pack(side=tk.LEFT)

        self.next_button = tk.Button(controls, text="Next Step", command=self.next_step)
        self.next_button.pack(side=tk.LEFT, padx=(8, 0))

        self.step_label = tk.Label(controls, text="", bg="white", fg="dim gray", font=("Arial", 9))
        self.step_label.pack(side=tk.LEFT, padx=(14, 0))

    def select_item(self, code: str) -> None:
        """Select an item by code and display its first step."""
        self.current_code = code
        self.step_index = 0
        item = self.graph.get(code)
        uses_text = ", ".join(item.uses) if item.uses else "none"

        self.item_title.config(text=f"{item.code}: {item.title}")
        self.item_meta.config(
            text=f"Kind: {item.kind} | Level: {self.levels[code]} | Uses: {uses_text}"
        )
        self.item_text.config(text=item.text)
        self.sub_footer_label.config(text=f"{len(self.order)} items | Level {self.levels[code]}")

        for btn_code, btn in self.item_buttons.items():
            bg_color = "light steel blue" if btn_code == code else "white"
            btn.config(bg=bg_color)

        self.show_step()

    def prev_step(self) -> None:
        """Go to the previous step."""
        if self.step_index > 0:
            self.step_index -= 1
            self.show_step()

    def next_step(self) -> None:
        """Go to the next step."""
        steps = self.steps_by_code.get(self.current_code, ())
        if self.step_index < len(steps) - 1:
            self.step_index += 1
            self.show_step()

    def redraw_current(self) -> None:
        """Redraw the current step shapes when the canvas resizes."""
        if not self.current_code:
            return
        steps = self.steps_by_code.get(self.current_code, ())
        if not steps:
            draw_shapes(self.canvas, ())
            return
        draw_shapes(self.canvas, steps[self.step_index].shapes)

    def show_step(self) -> None:
        """Draw the current step and update labels and buttons."""
        steps = self.steps_by_code.get(self.current_code, ())
        if not steps:
            self.step_note.config(text="No steps available for this item.")
            self.step_label.config(text="Step 0 / 0")
            self.prev_button.config(state=tk.DISABLED)
            self.next_button.config(state=tk.DISABLED)
            draw_shapes(self.canvas, ())
            self.footer_label.config(text=f"{self.current_code} | 0 steps")
            return

        step = steps[self.step_index]
        total = len(steps)
        self.step_note.config(text=step.note)
        self.step_label.config(text=f"Step {self.step_index + 1} / {total}")
        self.prev_button.config(state=tk.NORMAL if self.step_index > 0 else tk.DISABLED)
        self.next_button.config(state=tk.NORMAL if self.step_index < total - 1 else tk.DISABLED)
        draw_shapes(self.canvas, step.shapes)
        self.footer_label.config(
            text=f"Viewing {self.current_code} | Step {self.step_index + 1} of {total}"
        )

    def run(self) -> None:
        """Start the Tkinter loop."""
        self.root.mainloop()


def main() -> None:
    """Run the final Euclid's Elements window."""
    root = tk.Tk()
    app = EuclidApp(root)
    app.run()


if __name__ == "__main__":
    main()