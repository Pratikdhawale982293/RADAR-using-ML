def virtual_array_positions(Nt, Nr, d):
    positions = []
    for tx in range(Nt):
        for rx in range(Nr):
            pos = tx*(Nr*d) + rx*d
            positions.append(pos)
    return positions