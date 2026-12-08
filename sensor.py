def status_air(level):
    if level < 50:
        return "AMAN"
    elif 50 < level <= 79:
        return "WASPADA"
    else:
        return "BAHAYA"

print(status_air(79))