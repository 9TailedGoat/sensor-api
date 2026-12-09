import json

def save_readings(readings, filename):
    with open(filename, "w") as file:
        json.dump(readings, file, indent=2)

def load_readings(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def get_water_status(level):
    if level < 50:
        return "SAFE"
    elif 50 <= level <= 79:
        return "WARNING"
    else:
        return "DANGER"

def get_highest_level(data):
    all_levels = []
    for item in data:
        all_levels.append(item["level"])
    return max(all_levels)

def parse_level(text):
    try:
        level = int(text)
    except ValueError:
        return None
    if level < 0 or level > 100:
        return None
    return level

def add_reading(readings):
    sensor_name = input("Sensor name: ")
    text = input("Water level (0-100): ")
    level = parse_level(text)
    if level is None:
        print("Invalid level")
        return
    readings.append({"sensor": sensor_name, "level": level})
    print("Reading added")


def show_readings(readings):
    if not readings:
        print("No readings yet")
        return
    for item in readings:
        print(item["sensor"], item["level"], get_water_status(item["level"]))

def main():
    readings = load_readings("readings.json")
    while True:
        print()
        print("1. Add reading")
        print("2. Show all readings")
        print("3. Show highest level")
        print("4. Save and quit")
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_reading(readings)
        elif choice == "2":
            show_readings(readings)
        elif choice == "3":
            print("Highest Level : ", get_highest_level(readings))
        elif choice == "4":
            save_readings(readings, "readings.json")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()