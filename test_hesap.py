from hesap import ortalama

def test_ortalama():
    assert ortalama([2, 4]) == 3
    assert ortalama([10, 20, 30]) == 20