def normalize(s: str) -> str:
    """Return `s` lowercased, stripped, with inner whitespace runs collapsed to one space.

    Raises:
        TypeError: if `s` is not a string.
    """
    if not isinstance(s, str):
        raise TypeError(f"normalize() expects a str, got {type(s).__name__}")
    return " ".join(s.split()).lower()


def is_palindrome_in_place(s: str) -> bool:
    """Return True if `s` reads the same backwards, ignoring case and punctuation.

    Uses O(1) extra space: no cleaned copy is built.
    """
    left = 0
    right = len(s) - 1

    while left < right:
        # walk `left` forward until it lands on a letter or digit
        while left < right and not s[left].isalnum():
            left += 1

        # walk `right` backward until it lands on a letter or digit
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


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


def have_same_characters(a: str, b: str) -> bool:
    """Return True if both strings contain the same characters in the same order,
    ignoring case and non-alphanumeric characters."""
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        while i < len(a) and not a[i].isalnum():
            i += 1
        while j < len(b) and not b[j].isalnum():
            j += 1

        if i == len(a) or j == len(b):  # nothing left to compare
            break

        if a[i].lower() != b[j].lower():
            return False
        i += 1
        j += 1

    # final sweep past any trailing punctuation
    while i < len(a) and not a[i].isalnum():
        i += 1
    while j < len(b) and not b[j].isalnum():
        j += 1

    return i == len(a) and j == len(b)


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in `text`."""
    return len(text.split())


def char_frequency(text: str) -> dict[str, int]:
    """Return a count of each alphanumeric character in `text`.

    Case-insensitive: 'A' and 'a' are counted together under 'a'.
    Non-alphanumeric characters (spaces, punctuation) are ignored.
    """
    count_dict: dict[str, int] = {}
    for char in text.lower():
        if char.isalnum():
            count_dict[char] = count_dict.get(char, 0) + 1
    return count_dict


def mask_sensitive(text: str, keep: int = 4) -> str:
    """Return `text` with all but the last `keep` characters replaced by '*'.

    Strings of length <= keep are masked entirely, so a short value is never
    returned in plain text.

    Raises:
        ValueError: if `keep` is negative.
    """
    if keep < 0:
        raise ValueError(f"keep must be non-negative, got {keep}")
    if len(text) <= keep:
        return "*" * len(text)

    split_at = len(text) - keep
    return "*" * split_at + text[split_at:]


def to_snake_case(text: str) -> str:
    """Return `text` lowercased with words joined by underscores.

    Raises:
        ValueError: if `text` is empty or only whitespace.
    """
    if not text.strip():
        raise ValueError("value cannot be empty")
    raw_text_list = text.lower().split()
    return "_".join(raw_text_list)
