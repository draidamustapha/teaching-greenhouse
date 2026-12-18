"""Double hashing with explicit probe steps. Uses a fixed prime capacity of 11."""

CAPACITY = 11


def put(table, key, value):
    """Insert or update an integer key. Return the slot used."""
    start = key % CAPACITY
    stride = 1 + (key % (CAPACITY - 1))

    for i in range(CAPACITY):
        index = (start + i * stride) % CAPACITY
        entry = table[index]

        if entry is None:
            table[index] = (key, value)
            return index

        stored_key, _ = entry
        if stored_key == key:
            table[index] = (key, value)
            return index

    raise OverflowError("Hash table is full")


def find(table, key):
    """Return the slot for an integer key, or None if it is absent."""
    start = key % CAPACITY
    stride = 1 + (key % (CAPACITY - 1))

    for i in range(CAPACITY):
        index = (start + i * stride) % CAPACITY
        entry = table[index]

        if entry is None:  # No deletions in this example.
            return None

        stored_key, _ = entry
        if stored_key == key:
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
