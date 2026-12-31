def szavak_szama(szoveg: str) -> int:
    """Hány szó van a szövegben? A szavakat tetszőleges számú szóköz, tabulátor vagy sortörés választja el."""
    return len(szoveg.split(" "))
