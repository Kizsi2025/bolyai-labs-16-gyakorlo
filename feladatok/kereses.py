def binaris_kereses(lista: list[int], cel: int) -> int:
    """A cel indexe a növekvő sorrendű listában, vagy -1, ha nincs benne."""
    also, felso = 0, len(lista) - 1
    while also <= felso:
        kozep = (also + felso) // 2
        if lista[kozep] == cel:
            return kozep
        if lista[kozep] < cel:
            also = kozep
        else:
            felso = kozep - 1
    return -1
