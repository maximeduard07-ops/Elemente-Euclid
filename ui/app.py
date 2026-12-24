import tkinter as tk


class EuclidApp:

    def __init__(self, root: tk.Tk) -> None:
        """Build the basic layout."""
        self.root = root
        self.root.title("Euclid's Elements")
        self.root.geometry("900x620")
        self.root.minsize(760, 520)

        self.step_index = 0

        self.build_header()
        self.build_footer()
        self.build_body()
        self.update_step_label()

    def build_header(self) -> None:
        """Create the top header bar."""
        header = tk.Frame(self.root, bg="navy", height=52)
        header.pack(side=tk.TOP, fill=tk.X)
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="Euclid's Elements",
            bg="navy",
            fg="white",
            font=("Arial", 15, "bold"),
        )
        title.pack(side=tk.LEFT, padx=16)

    def build_footer(self) -> None:
        """Create the bottom footer bar."""
        footer = tk.Frame(self.root, bg="gainsboro", height=32)
        footer.pack(side=tk.BOTTOM, fill=tk.X)
        footer.pack_propagate(False)

        self.footer_label = tk.Label(
            footer,
            text="Main footer",
            bg="gainsboro",
            fg="black",
            font=("Arial", 9),
        )
        self.footer_label.pack(side=tk.LEFT, padx=12)

    def build_body(self) -> None:
        """Create the left and right panels."""
        body = tk.Frame(self.root, bg="white")
        body.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        left = tk.Frame(body, bg="whitesmoke", width=250)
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
            text="Sub-footer",
            bg="lightgray",
            fg="black",
            font=("Arial", 9),
        )
        self.sub_footer_label.pack(side=tk.LEFT, padx=10)

        right = tk.Frame(body, bg="white", padx=18, pady=14)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(
            right,
            width=520,
            height=360,
            bg="white",
            highlightthickness=1,
            highlightbackground="slate gray",
        )
        self.canvas.pack(anchor="w", pady=(0, 10))

        controls = tk.Frame(right, bg="white")
        controls.pack(fill=tk.X)

        tk.Button(controls, text="Previous Step", command=self.prev_step).pack(side=tk.LEFT)
        tk.Button(controls, text="Next Step", command=self.next_step).pack(
            side=tk.LEFT, padx=(8, 0)
        )

        self.step_label = tk.Label(controls, text="", bg="white", fg="dim gray", font=("Arial", 9))
        self.step_label.pack(side=tk.LEFT, padx=(14, 0))

    def prev_step(self) -> None:
        """Go to the previous step."""
        if self.step_index > 0:
            self.step_index -= 1
            self.update_step_label()

    def next_step(self) -> None:
        """Go to the next step."""
        self.step_index += 1
        self.update_step_label()

    def update_step_label(self) -> None:
        """Update the step counter label."""
        self.step_label.config(text=f"Step {self.step_index + 1}")

    def run(self) -> None:
        """Start the Tkinter loop."""
        self.root.mainloop()


def main() -> None:
    """Run the v1 window."""
    root = tk.Tk()
    app = EuclidApp(root)
    app.run()


if __name__ == "__main__":
    main()