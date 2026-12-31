"""A szabály: a hibát a kódban javítjuk, a teszteken nem. Ez a teszt figyeli, hogy a tesztfájlok változatlanok-e."""
import hashlib
from pathlib import Path

UJJLENYOMAT = {
    "test_szoszamlalo.py": "eadee69c73158a6ae3720c5ebe23b2f5c68292a3fceea9ad8a5a8eebeb5479ab",
    "test_kvota.py": "793cb989822e9a7c785302923263af3b70b2fac33ba40f9fb4255af02d1aae89",
    "test_kereses.py": "f5e07ceddfba04ed10074be2330fb974f53800e1203b3ad222eb7d3c6e02bf4f",
    "test_jelszo.py": "6dbfe05b7dee0873ac298368d95b6213a4ad3d03dbe379383339a5b7ef96d082",
}


def test_tesztek_valtozatlanok():
    for nev, hash_ in UJJLENYOMAT.items():
        tartalom = (Path(__file__).parent / nev).read_text(encoding="utf-8").replace("\r\n", "\n")
        assert hashlib.sha256(tartalom.encode()).hexdigest() == hash_, f"{nev} megváltozott – a tesztet nem írjuk át!"
