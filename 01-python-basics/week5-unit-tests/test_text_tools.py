from text_tools import initials, reverse_words


def test_initials():
    assert initials("eren kurt") == "EK"
    assert initials("naz") == "N"
    assert initials("emre memre kurt") == "EMK"
    assert initials("TEST KULLANICIS") == "TK"

def test_reverse_words():
    assert reverse_words("bu cümleyi terse çevir") == "çevir terse cümleyi bu"
    assert reverse_words("kelime") == "kelime"
    assert reverse_words("") == ""
    assert reverse_words(" ") == ""
