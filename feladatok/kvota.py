def engedelyezett(kerések_percenként: int, csomag: str = "alap") -> bool:
    """Belefér-e a kérés a percenkénti korlátba? Alap csomag: legfeljebb 60, pro csomag: legfeljebb 600 kérés/perc."""
    korlat = {"alap": 60, "pro": 600}[csomag]
    return kerések_percenként < korlat
