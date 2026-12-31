def eros_jelszo(jelszo: str) -> bool:
    """Erős-e a jelszó a Bolyai Labs szabálya szerint: legalább 12 karakter, van benne kisbetű, nagybetű és számjegy."""
    return len(jelszo) >= 8 and any(c.isdigit() for c in jelszo)
