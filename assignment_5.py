import json
from math import ceil


def parse_line(line):
    line = line.strip()
    l = line.split(",")
    if len(l) != 2:
        raise ValueError("expected 2 values")
    bread = l[0].strip().lower()

    loaves_str = l[1].strip()

    if not loaves_str.isdigit():
        raise ValueError("loaves must be a whole number")
    loaves = int(loaves_str)


    if loaves > 200 or loaves < 1:
        raise ValueError("loaves must be from 1 to 200")

    return (bread, loaves)

assert parse_line("baguette,48\n") == ("baguette", 48)
assert parse_line(" Bun , 60 ") == ("bun", 60)


def trays_needed(loaves):
    return ceil(loaves / 12)

assert trays_needed(30) == 3
assert trays_needed(24) == 2
assert trays_needed(1) == 1



def load_totals(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

assert load_totals("no_such_file.json") == {}


totals = load_totals("totals.json")

lines = []
found = True


try:
    with open("today.csv", 'r') as td:
        td.readline()
        for line in td:
            lines.append(line)

except FileNotFoundError:
    print("File today.csv not found")
    found = False


if found:
    accepted = 0
    rejected = 0
    today_loaves = 0

    errors = []

    for i in range(len(lines)):
        if lines[i].strip() == "":
            continue
        try:
            bread, loaves = parse_line(lines[i])
            totals[bread] = totals.get(bread, 0) + loaves
            today_loaves += loaves
            accepted += 1

        except ValueError as error:
            rejected += 1
            errors.append(f"line {i + 2}: {error}")

    with open("errors.txt", 'w') as fr:

        for error in errors:
            fr.write(error + "\n")

    with open("totals.json", 'w') as ft:
        json.dump(totals, ft, indent=2)

    with open("history.txt", 'a') as h:
        h.write(f"{accepted} accepted, {rejected} rejected, {today_loaves} loaves\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Loaves today: {today_loaves}")
    print(f"Trays needed: {trays_needed(today_loaves)}")

    if totals:
        print("Totals:")

        top_bread = ""
        top_loaves = 0
        for bread, loaves in totals.items():
            print(f"  {bread}: {loaves}")
            if loaves > top_loaves:
                top_loaves = loaves
                top_bread = bread
        print(f"Top bread: {top_bread} ({top_loaves} loaves)")
    else:
        print("Totals: none")