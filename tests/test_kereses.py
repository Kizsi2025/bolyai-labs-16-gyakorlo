from feladatok.kereses import binaris_kereses


def test_megtalalja():
    assert binaris_kereses([1, 3, 5, 7, 9], 7) == 3
    assert binaris_kereses([1, 3, 5, 7, 9], 1) == 0


def test_nincs_benne():
    assert binaris_kereses([1, 3, 5, 7, 9], 8) == -1
    assert binaris_kereses([], 4) == -1
