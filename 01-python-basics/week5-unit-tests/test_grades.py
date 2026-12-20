from grades import letter_grade


def test_a():
    assert letter_grade(90) == "A"
    assert letter_grade(100) == "A"


def test_b():    
    assert letter_grade(80) == "B"
    assert letter_grade(89) == "B"


def test_c():    
    assert letter_grade(70) == "C"
    assert letter_grade(79) == "C"


def test_d():    
    assert letter_grade(60) == "D"
    assert letter_grade(69) == "D"

    
def test_f():    
    assert letter_grade(59) == "F"
    assert letter_grade(0) == "F"

