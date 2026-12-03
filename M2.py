import csv
from datetime import datetime

FILE = "items.csv"
FIELDS = ["status", "name", "category", "colour", "location", "date", "description"]

def clean(text):
    return text.strip().lower()

def load_items():
    try:
        with open(FILE, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []

def save_items(items):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(items)

def report(items, status):
    item = {"status": status}
    for field in FIELDS[1:]:
        item[field] = input(field.title() + ": ").strip()

    try:
        datetime.strptime(item["date"], "%d-%m-%Y")
    except ValueError:
        print("Use date format DD-MM-YYYY.")
        return

    if not item["name"] or not item["location"]:
        print("Name and location are required.")
        return

    items.append(item)
    save_items(items)
    print("Report saved.")

def score(lost, found):
    points = 0
    if lost["name"] and clean(lost["name"]) == clean(found["name"]):
        points += 30
    elif lost["category"] and clean(lost["category"]) == clean(found["category"]):
        points += 15

    if lost["location"] and clean(lost["location"]) == clean(found["location"]):
        points += 25
    if lost["colour"] and clean(lost["colour"]) == clean(found["colour"]):
        points += 10

    try:
        d1 = datetime.strptime(lost["date"], "%d-%m-%Y")
        d2 = datetime.strptime(found["date"], "%d-%m-%Y")
        if abs((d1 - d2).days) <= 2:
            points += 15
    except ValueError:
        pass

    words1 = set(clean(lost["description"]).replace(",", " ").replace(".", " ").split())
    words2 = set(clean(found["description"]).replace(",", " ").replace(".", " ").split())
    common = words1 & words2
    points += min(20, len(common) * 5)
    return points

def search(items):
    query = clean(input("Search word: "))
    for number, item in enumerate(items, start=1):
        details = clean(" ".join(item.values()))
        if query and query in details:
            print(number, item["status"], item["name"], item["location"])

def matches(items):
    lost = [x for x in items if x["status"] == "lost"]
    found = [x for x in items if x["status"] == "found"]
    if not lost or not found:
        print("Report at least one lost and one found item.")
        return

    any_match = False
    for a in lost:
        for b in found:
            points = score(a, b)
            if points >= 50:
                any_match = True
                print(a["name"], "<->", b["name"], "| Score:", points)
                print("Please verify with college staff.")
    if not any_match:
        print("No possible match. Try adding more details.")

def view(items):
    names = [x["name"] for x in items]
    places = [x["location"] for x in items]
    for number, (name, place) in enumerate(zip(names, places), start=1):
        print(number, name, "-", place)

def main():
    items = load_items()
    while True:
        print("\n1 Lost  2 Found  3 Search  4 Match  5 View  6 Exit")
        choice = input("Choose: ").strip()
        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("Invalid choice.")
            continue
        if choice == "1":
            report(items, "lost")
        elif choice == "2":
            report(items, "found")
        elif choice == "3":
            search(items)
        elif choice == "4":
            matches(items)
        elif choice == "5":
            view(items)
        elif choice == "6":
            break
        else:
            break

if __name__ == "__main__":
    main()
