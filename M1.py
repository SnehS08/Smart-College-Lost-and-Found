def get_lost_item():
    print("\n--- Report Lost Item ---")

    name = input("Enter item name: ")
    location = input("Enter location where it was lost: ")
    date = input("Enter date (DD/MM/YYYY): ")
    description = input("Enter item description: ")

    return {
        "name": name,
        "location": location,
        "date": date,
        "description": description
    }


def get_found_item():
    print("\n--- Report Found Item ---")

    name = input("Enter item name: ")
    location = input("Enter location where it was found: ")
    date = input("Enter date (DD/MM/YYYY): ")
    description = input("Enter item description: ")

    return {
        "name": name,
        "location": location,
        "date": date,
        "description": description
    }


def match_score(lost, found):
    score = 0

    if lost["name"].lower() == found["name"].lower():
        score += 40

    if lost["location"].lower() == found["location"].lower():
        score += 25

    if lost["date"] == found["date"]:
        score += 15

    if lost["description"].lower() == found["description"].lower():
        score += 20

    return score


# Main program
print("======================================")
print(" SMART COLLEGE LOST-AND-FOUND SYSTEM")
print("======================================")

lost_item = get_lost_item()
found_item = get_found_item()

score = match_score(lost_item, found_item)

print("\n---------- MATCH RESULT ----------")
print("Lost Item :", lost_item["name"])
print("Found Item:", found_item["name"])
print("Match Score:", score, "%")

if score >= 60:
    print("Possible Match Found!")
else:
    print("No strong match found.")






