from hesap import ortalama

def test_ortalama():
    assert ortalama([2, 4]) == 3
    assert ortalama([10, 20, 30]) == 20

def test_bos_liste():
    assert ortalama([]) == 0

def test_tek_eleman():
    assert ortalama([5]) == 5