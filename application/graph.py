from domain.models import Item


class Graph:
    """Stores Euclid items and checks how they depend on each other."""

    def __init__(self) -> None:
        """Create an empty proof graph."""
        self._items: dict[str, Item] = {}

    def add(self, item: Item) -> None:
        """Add an item to the graph."""
        if item.code in self._items:
            raise ValueError(f"Item {item.code!r} already exists.")
        self._items[item.code] = item

    def get(self, code: str) -> Item:
        """Return the item with the given code."""
        if code not in self._items:
            raise KeyError(f"Item {code!r} not found.")
        return self._items[code]

    def all_items(self) -> list[Item]:
        """Return a list of all items in the graph."""
        return list(self._items.values())

    def used_by(self, code: str) -> list[str]:
        """Return codes of items that use the given code."""
        result: list[str] = []
        for item in self._items.values():
            if code in item.uses:
                result.append(item.code)
        return result

    def check(self) -> None:
        """Check that all dependencies exist and there are no cycles."""
        for item in self._items.values():
            for dep in item.uses:
                if dep not in self._items:
                    raise ValueError(f"Item {item.code!r} uses missing item {dep!r}.")

        done: set[str] = set()
        visiting: set[str] = set()

        def visit(code: str) -> None:
            """Visit an item and its dependencies to catch cycles."""
            if code in done:
                return
            if code in visiting:
                raise ValueError(f"Cycle found involving {code!r}.")
            visiting.add(code)
            for dep in self._items[code].uses:
                visit(dep)
            visiting.remove(code)
            done.add(code)

        for code in self._items:
            visit(code)

    def levels(self) -> dict[str, int]:
        """Return the depth level for each item code."""
        self.check()
        result: dict[str, int] = {}

        def find_level(code: str) -> int:
            """Compute the depth level for one item code."""
            if code in result:
                return result[code]
            uses = self._items[code].uses
            if not uses:
                result[code] = 0
                return 0
            best = 0
            for dep in uses:
                lvl = find_level(dep)
                if lvl > best:
                    best = lvl
            result[code] = best + 1
            return result[code]

        for code in self._items:
            find_level(code)
        return result

    def order(self) -> list[str]:
        """Return item codes with dependencies before the items that use them."""
        self.check()
        result: list[str] = []
        done: set[str] = set()

        def visit(code: str) -> None:
            """Add dependencies before adding the item itself."""
            if code in done:
                return
            for dep in self._items[code].uses:
                visit(dep)
            done.add(code)
            result.append(code)

        for code in self._items:
            visit(code)
        return result
