# Artificial Structures: Python examples

The companion code shelf for [Data Structures and Algorithms in the Live Garden](https://aidamustapha.my/data-structures#python-code).

| Topic | Beginner Python | Elegant Python |
| --- | --- | --- |
| Collision Canyon: Double hashing | [Beginner script](collision-canyon/double_hashing_beginner.py) | [Elegant script](collision-canyon/double_hashing_elegant.py) |

Open either `.py` file in Thonny and press **Run**. No extra packages are required. Start with Beginner to see each decision explicitly, then compare the Elegant version, which uses a generator to share the probe sequence between insertion and lookup.

Both examples use integer keys, a fixed prime capacity of 11 and the same demonstration. Each insertion begins at `i = 0`; the table retains its earlier entries. This specimen covers insertion, update and lookup. It does not implement deletion, tombstones or resizing.
