from feladatok.szoszamlalo import szavak_szama


def test_egyszeru():
    assert szavak_szama("alma körte szilva") == 3


def test_tobb_szokoz_es_sortores():
    assert szavak_szama("  alma   körte\tszilva\n") == 3


def test_ures():
    assert szavak_szama("") == 0
