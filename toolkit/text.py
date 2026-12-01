
def normalize(s: str) -> str:
    """Return `s` lowercased, stripped, with inner whitespace runs collapsed to one space.

    Raises:
        TypeError: if `s` is not a string.
    """
    if not isinstance(s, str):
        raise TypeError(f"normalize() expects a str, got {type(s).__name__}")
    return " ".join(s.split()).lower()


def is_palindrome_in_place(s: str) -> bool:
    """Return True if `s` reads the same backwards, ignoring case and non-alphanumeric characters."""
    result = "".join(ch for ch in s.lower() if ch.isalnum())
    return result == result[::-1]


def is_palindrome_two_pointers(s: str) -> bool:
    """Return True if `s` reads the same backwards, ignoring case and punctuation."""
    cleaned = "".join(ch for ch in s.lower() if ch.isalnum())

    left = 0
    right = len(cleaned) - 1

    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1

    return True
        





