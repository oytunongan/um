from um import count

def test_value():
    assert count("um") == 1
    assert count("yummy") == 0

def test_count():
    assert count("um, okay!") == 1
    assert count("dummy support") == 0

def test_struc():
    assert count("UM, okay!") == 1
    assert count("um, okay!") == 1
