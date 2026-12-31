from feladatok.kvota import engedelyezett


def test_alap_hatarertekek():
    assert engedelyezett(59) and engedelyezett(60)
    assert not engedelyezett(61)


def test_pro():
    assert engedelyezett(600, "pro") and not engedelyezett(601, "pro")
