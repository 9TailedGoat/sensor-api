def status_air(level):
    if level < 50:
        return "AMAN"
    elif 50 <= level <= 79:
        return "WASPADA"
    else:
        return "BAHAYA"

#level = [42, 55, 61]
#print(level[0])      # 42, item pertama
#level.append(70)     # tambah item di akhir
#print(len(level))    # 4



data_sensor = [
    {"sensor": "A1", "level": 42},
    {"sensor": "A2", "level": 65},
    {"sensor": "A3", "level": 85},
]

for item in data_sensor :
    print(item["sensor"], item["level"], status_air(item["level"]))

def level_tertinggi(data):
    semua_level = []
    for item in data:
        semua_level.append(item["level"])
    return max(semua_level)

print("Level Tertinggi : ", level_tertinggi(data_sensor))