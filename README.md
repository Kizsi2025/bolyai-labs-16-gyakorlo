# Bolyai Labs – 16. blokk, 1. óra: kézi önjavító hurok (gyakorlás)

Négy hibás függvény a `feladatok/` mappában, mindegyikhez tesztek a `tests/` mappában. A feladat: **te legyél a hurok.**

```
futtatás (pytest) → a hiba kiolvasása → javítás kérése az MI-től → alkalmazás → újra futtatás
```

- [ ] saját repó ebből a sablonból (pl. `hurok-13b-07`), klón, venv, `pip install -r requirements.txt`
- [ ] `python -m pytest -q` – az elején 7 piros
- [ ] feladatonként a kör: `python -m pytest tests/test_kvota.py -q`, a hiba az MI-asszisztensnek, javítás, újra
- [ ] minden kört írj be a `HUROK_NAPLO.md`-be, és válaszolj a 4 kérdésre
- [ ] commit, push – az Actions fülön a **Hurok-gyakorlo** zöld

**Két szabály:** a tesztfájlokat nem írhatod át (egy teszt figyeli), és ha egy teszt 5 másodpercnél tovább fut, a pytest-timeout leállítja.

Ez a gyakorlás nem jár ponttal – a 2. órai Senior mérésen ugyanezt a kört **programból** kell megépítened.
