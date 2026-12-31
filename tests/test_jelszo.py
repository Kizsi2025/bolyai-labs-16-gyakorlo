from feladatok.jelszo import eros_jelszo


def test_eros():
    assert eros_jelszo("Bolyai2026Labs")


def test_tul_rovid():
    assert not eros_jelszo("Bolyai2026")      # 10 karakter


def test_hianyzo_karakterfajta():
    assert not eros_jelszo("bolyai2026labs")  # nincs nagybetű
    assert not eros_jelszo("BolyaiJanosLabs")  # nincs számjegy
