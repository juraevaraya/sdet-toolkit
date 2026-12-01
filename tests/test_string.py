import pytest
from toolkit import text


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("  Hello World  ", "hello world"),
        ("Active", "active"),
        ("Anything  ", "anything"),
        ("already normal", "already normal"),
        ("  ", ""),
        ("", ""),
        ("a   b     c", "a b c"),
        ("  \t Hello   World \n ", "hello world"),
        (" @Water! ", "@water!"),
        (" 123 ", "123"),
    ],
)
def test_normalize(raw, expected):
    assert text.normalize(raw) == expected


@pytest.mark.parametrize("bad_input", [None, 42, 3.14, [], {}, True])
def test_normalize_rejects_non_strings(bad_input):
    with pytest.raises(TypeError, match="expects a str"):
        text.normalize(bad_input)

@pytest.mark.parametrize("raw_text, expected", [
    ('Anna', True),
    ('RaceCar', True),
    ('mom', True),
    ('sister', False),
    ('A man, a plan, a canal: Panama', True),
    ('12321', True)
])
def test_ispalindrome_returns_correct_answer(raw_text, expected):
    assert text.is_palindrome_in_place(raw_text) == expected

@pytest.mark.parametrize("raw_text, expected", [
    ('Anna', True),
    ('RaceCar', True),
    ('mom', True),
    ('sister', False),
    ('A man, a plan, a canal: Panama', True),
    ('12321', True)
])
def test_ispalindrome_two_pointers_correct(raw_text, expected):
    assert text.is_palindrome_two_pointers(raw_text) == expected
