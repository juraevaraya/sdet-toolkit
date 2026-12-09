import pytest
from toolkit.text import *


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
    assert normalize(raw) == expected


@pytest.mark.parametrize("bad_input", [None, 42, 3.14, [], {}, True])
def test_normalize_rejects_non_strings(bad_input):
    with pytest.raises(TypeError, match="expects a str"):
        normalize(bad_input)

@pytest.mark.parametrize("raw_text, expected", [
    ('Anna', True),
    ('RaceCar', True),
    ('mom', True),
    ('sister', False),
    ('A man, a plan, a canal: Panama', True),
    ('12321', True)
])
def test_ispalindrome_returns_correct_answer(raw_text, expected):
    assert is_palindrome_in_place(raw_text) == expected

@pytest.mark.parametrize("raw_text, expected", [
    ('Anna', True),
    ('RaceCar', True),
    ('mom', True),
    ('sister', False),
    ('A man, a plan, a canal: Panama', True),
    ('12321', True)
])
def test_ispalindrome_two_pointers_correct(raw_text, expected):
    assert is_palindrome_two_pointers(raw_text) == expected


@pytest.mark.parametrize("text_a, text_b, expected", [
    ("Hello, World!", "helloworld", True),
    ("a-b-c", "abd", False),
    ("abc", "ab", False),          # your docstring's own case
    ("ab", "abc", False),          # reversed — shorter string first
    ("abc", "abc!!!", True),       # trailing punctuation
    ("ab!!!", "abc", False),       # the IndexError case
    ("", "", True),
    ("!!!", "", True),             # both clean to empty
    ("ABC", "abc", True),          # case only
    ("a b c", "abc", True),
])
def test_both_have_same_chars(text_a, text_b, expected):
    assert have_same_characters(text_a, text_b) == expected


@pytest.mark.parametrize("words, expected_count", [
    ("hello world", 2),
    ("bay tree circle", 3),
    ("eat an apple a day", 5),      # fixed
    ("hello", 1),                   # single word
    ("", 0),                        # empty string
    ("   ", 0),                      # whitespace only
    ("  hello  world  ", 2),        # leading/trailing whitespace
    ("a   b     c", 3),             # multiple inner spaces
    ("line one\nline two", 4),      # newline as separator
    ("hello, world!", 2),           # punctuation attached to words
])
def test_word_count_returns_number_of_words(words, expected_count):
    assert word_count(words) == expected_count


@pytest.mark.parametrize("text, expected", 
[ 
    ("banana", {'b':1, 'a': 3, 'n': 2}),
    ("eat an apple a day", {'e': 2, 'a': 5, 't': 1, 'n': 1, 'p': 2, 'l': 1, 'd': 1, 'y': 1}),
    (" ", {}),
    ("11222344455555", {'1': 2, '2': 3, '3': 1, '4': 3, '5': 5}),
    ("Aa", {'a': 2}),              # case-insensitive by design
    ("BANANA", {'b': 1, 'a': 3, 'n': 2}),   # same counts as "banana"

])
def test_char_frequency_counts_each_character(text, expected):
    assert char_frequency(text) == expected


@pytest.mark.parametrize("text, expected", [
    ('secret', "**cret"),
    ('sjhf247jgs!!!', '*********s!!!'),
    ('234567859900', '********9900'),
    ('home', '****'),                    # len == keep, fully masked
    ('car', '***'),                      # shorter than keep
    ('', ''),                            # empty
    (' ', '*'),                          # single char
])
def test_mask_sensitive_covers_secret(text, expected):
    assert mask_sensitive(text) == expected

@pytest.mark.parametrize("text, keep, expected", [
    ("4111111111111111", 4, "************1111"),
    ("4111111111111111", 2, "**************11"),
    ("secret", 0, "******"),             # keep nothing — the -0 trap
    ("secret", 6, "******"),             # keep == len
    ("secret", 8, "******"),             # keep > len
])
def test_mask_sensitive_respects_keep(text, keep, expected):
    assert mask_sensitive(text, keep=keep) == expected


def test_mask_sensitive_rejects_negative_keep():
    with pytest.raises(ValueError, match="non-negative"):
        mask_sensitive("secret", keep=-1)

@pytest.mark.parametrize("text, expected", 
[
    ('apple banana grape', 'apple_banana_grape'),
    ('User Login Page', 'user_login_page'),
    ('Five star tennis', 'five_star_tennis'),
    ('phone', 'phone'),
    ('Sunday', 'sunday'),
    ('  User   Login  ', 'user_login'),   # extra whitespace
    ('ALLCAPS', 'allcaps'),
])
def test_snake_case_returns_snake_case_text(text, expected):
    assert to_snake_case(text) == expected

@pytest.mark.parametrize("bad", ['', '   ', '\t\n'])
def test_to_snake_case_rejects_blank_input(bad):
    with pytest.raises(ValueError, match='cannot be empty'):
        to_snake_case(bad)

