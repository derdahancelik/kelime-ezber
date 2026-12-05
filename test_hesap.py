from hesap import ortalama

def test_pozitif_sayilar():
    assert ortalama([10, 20, 30]) == 20


def test_negatif_sayilar():
    assert ortalama([-10, -20, -30]) == -20


def test_karisik_sayilar():
    assert ortalama([-10, 0, 10]) == 0


def test_bos_liste():
    assert ortalama([]) == 0


def test_tek_sayi():
    assert ortalama([42]) == 42