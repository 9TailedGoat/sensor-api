def get_water_status(level):
    if level < 50:
        return "SAFE"
    elif 50 <= level <= 79:
        return "WARNING"
    else:
        return "DANGER"

def parse_level(text):
    try:
        level = int(text)
    except ValueError:
        return None
    if level < 0 or level > 100:
        return None
    return level

while True:        
    text = input("Enter the water level: ")
    level = parse_level(text)

    if level != None :
        break
    
    print("Invalid input, please try again")

print(level, get_water_status(level))