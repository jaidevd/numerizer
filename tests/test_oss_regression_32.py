from numerizer import numerize


def test_fraction_after_big_prefix():
    assert numerize("two hundred and a half") == "200.5"
    assert numerize("one hundred and a half") == "100.5"
    assert numerize("one thousand and a half") == "1000.5"
    assert numerize("one million and three quarters") == "1000000.75"
