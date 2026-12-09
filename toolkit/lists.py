def dedupe_items(items: list) -> list:
    """Return `items` with duplicates removed, preserving first-seen order."""
    items = [i.lower() for i in items]
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flatten_nested(nested_list: list) -> list:
    """Return a new list with the outer level of nesting removed."""
    one_list = []
    for item in nested_list:
        if isinstance(item, list):
            one_list.extend(item)
        else:
            one_list.append(item)
    return one_list


def chunk(items: list, size: int) -> list[list]:
    """Split `items` into consecutive lists of at most `size` elements.

    The final chunk may be shorter than `size`.

    Raises:
        ValueError: if `size` is not positive.
    """
    if size <= 0:
        raise ValueError(f"size must be positive, got {size}")

    chunks = []
    for start in range(0, len(items), size):
        chunks.append(items[start : start + size])

    return chunks

