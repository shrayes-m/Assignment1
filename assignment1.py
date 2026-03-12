"""
CP1404 Assignment 1 - Travel Tracker
Name: Shrayes Mudvari
Date: 2026/03/09
GitHub Repository: https://github.com/shrayes-m/Assignment1
"""

import random

FILENAME = "places.csv"
VISITED = "v"
UNVISITED = "n"
MENU_PROMPT = "Menu:\nD - Display all places\nR - Recommend a random place\nA - Add a new place\nM - Mark a place as visited\nQ - Quit\n>>> "


def main():
    """Run the Travel Tracker program."""
    print("Travel Tracker 1.0 - by Shrayes Mudvari")
    places = load_places()
    print(f"{len(places)} places loaded from {FILENAME}")

    choice = ""
    while choice != "Q":
        choice = input(MENU_PROMPT).upper()
        if choice == "D":
            display_places(places)
        elif choice == "R":
            recommend_place(places)
        elif choice == "A":
            add_place(places)
        elif choice == "M":
            mark_visited(places)
        elif choice == "Q":
            save_places(places)
            print(f"{len(places)} places saved to {FILENAME}")
            print("Have a nice day :)")
        else:
            print("Invalid menu choice")


def load_places():
    """Load places from CSV file into a list of lists."""
    places = []
    try:
        with open(FILENAME, "r", encoding="utf-8") as in_file:
            for line in in_file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    name = parts[0]
                    country = parts[1]
                    priority = int(parts[2])
                    visited = parts[3]
                    places.append([name, country, priority, visited])
    except FileNotFoundError:
        print(f"Warning: {FILENAME} not found. Starting with empty list.")
    return places


def save_places(places):
    """Save places to CSV file."""
    with open(FILENAME, "w", encoding="utf-8") as out_file:
        for place in places:
            out_file.write(f"{place[0]},{place[1]},{place[2]},{place[3]}\n")


def get_sorted_places(places):
    """Return places sorted by visited status and priority."""
    return sorted(places, key=lambda p: (p[3] == VISITED, p[2]))


def display_places(places):
    """Display all places in sorted order."""
    if not places:
        print("No places to show")
        return

    sorted_places = get_sorted_places(places)
    max_name = max(len(place[0]) for place in sorted_places)
    max_country = max(len(place[1]) for place in sorted_places)

    unvisited_count = 0
    for i, place in enumerate(sorted_places, 1):
        marker = "*" if place[3] == UNVISITED else " "
        print(f"{marker}{i}. {place[0]:<{max_name}} in {place[1]:<{max_country}} priority {place[2]}")
        if place[3] == UNVISITED:
            unvisited_count += 1

    print(f"{len(places)} places. You still want to visit {unvisited_count} places.")


def recommend_place(places):
    """Recommend a random unvisited place."""
    unvisited_places = [place for place in places if place[3] == UNVISITED]
    if not unvisited_places:
        print("No places left to visit!")
        return

    place = random.choice(unvisited_places)
    print("Not sure where to visit next?")
    print(f"How about... {place[0]} in {place[1]}?")


def add_place(places):
    """Add a new place to the list."""
    name = get_non_blank_string("Name: ")
    country = get_non_blank_string("Country: ")
    priority = get_positive_integer("Priority: ")

    places.append([name, country, priority, UNVISITED])
    print(f"{name} in {country} (priority {priority}) added to Travel Tracker")


def mark_visited(places):
    """Mark a selected place as visited."""
    sorted_places = get_sorted_places(places)
    unvisited_places = [place for place in sorted_places if place[3] == UNVISITED]

    if not unvisited_places:
        print("No unvisited places")
        return

    display_places(places)
    number = get_valid_place_number(sorted_places)
    place = sorted_places[number - 1]

    if place[3] == VISITED:
        print(f"You have already visited {place[0]}")
    else:
        place[3] = VISITED
        print(f"{place[0]} in {place[1]} visited!")


def get_non_blank_string(prompt):
    """Get a non-blank string from the user."""
    value = input(prompt).strip()
    while value == "":
        print("Input cannot be blank")
        value = input(prompt).strip()
    return value


def get_positive_integer(prompt):
    """Get a positive integer from the user."""
    while True:
        try:
            number = int(input(prompt))
            if number > 0:
                return number
            print("Number must be > 0")
        except ValueError:
            print("Invalid input; enter a valid number")


def get_valid_place_number(places):
    """Get a valid place number from the user."""
    while True:
        try:
            number = int(input("Enter the number of a place to mark as visited\n>>> "))
            if number < 1:
                print("Number must be > 0")
            elif number > len(places):
                print("Invalid place number")
            else:
                return number
        except ValueError:
            print("Invalid input; enter a valid number")


if __name__ == '__main__':
    main()