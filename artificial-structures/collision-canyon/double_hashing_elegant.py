"""The same double hashing algorithm, with one reusable probe generator."""

CAPACITY = 11


def probe_indices(key):
    """Yield at most one full cycle of slots for an integer key."""
    start = key % CAPACITY
    stride = 1 + key % (CAPACITY - 1)
    for i in range(CAPACITY):
        yield (start + i * stride) % CAPACITY


def put(table, key, value):
    """Insert or update an integer key. Return the slot used."""
    for index in probe_indices(key):
        entry = table[index]
        if entry is None or entry[0] == key:
            table[index] = (key, value)
            return index
    raise OverflowError("Hash table is full")


def find(table, key):
    """Return the slot for an integer key, or None if it is absent."""
    for index in probe_indices(key):
        entry = table[index]
        if entry is None:  # No deletions in this example.
            break
        if entry[0] == key:
            return index
    return None


def main():
    table = [None] * CAPACITY
    for key in (18, 29, 40, 51):
        slot = put(table, key, str(key))
        print(f"Insert {key}: slot {slot}")
    print(f"Find 40: slot {find(table, 40)}")
    print(f"Find 62: {find(table, 62)}")


if __name__ == "__main__":
    main()
