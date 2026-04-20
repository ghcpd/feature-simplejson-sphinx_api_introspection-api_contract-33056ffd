"""Regression test for indented JSON key separator spacing."""
import simplejson as json


def test_indent_preserves_key_separator_space():
    """When indent is set and no explicit separators are given,
    the key separator must remain ': ' (with a trailing space).
    """
    result = json.dumps({"a": 1}, indent=2)
    # Pretty-printed output should have a space after the colon
    assert '"a": 1' in result, (
        "Expected key separator to include trailing space in indented "
        "output, got: %r" % result
    )


def test_indent0_key_separator_space():
    """indent=0 should still use ': ' as the key separator."""
    result = json.dumps({3: 1}, indent=0)
    assert '"3": 1' in result, (
        "Expected '\"3\": 1' in output, got: %r" % result
    )
