import csv
from tabulate import tabulate
import re

def main():
    date, operator_name, produced, scrapped = get_input()
    scrap_rate = calculate(produced, scrapped)
    good_parts = calculate_good(produced, scrapped)
    table = [["Date", date], ["Operator", operator_name], ["Scrap Rate", scrap_rate], ["Number of Good parts", good_parts]]
    make_summary(table)
    response = get_response()
    if response == "n":
        while True:
            new_date, new_operator, new_produced, new_scrapped = get_input()
            newscrap_rate = calculate(new_produced, new_scrapped)
            newgood_parts = calculate_good(new_produced, new_scrapped)
            new_table = [["Date", new_date], ["Operator", new_operator], ["Scrap Rate", newscrap_rate], ["Number of Good parts", newgood_parts]]
            make_summary(new_table)
            response = get_response()
            if response == "y":
                break
        with open("shift_report.csv", "a") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "operator name", "scrap_rate", "good_parts"])
            writer.writerow({"date": new_date, "operator name": new_operator, "scrap_rate": newscrap_rate, "good_parts": newgood_parts})
        print("Saved")
    else:
        with open("shift_report.csv", "a") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "operator name", "scrap_rate", "good_parts"])
            writer.writerow({"date": date, "operator name": operator_name, "scrap_rate": scrap_rate, "good_parts": good_parts})
        print("Saved")



def get_response():
    response = input("Is the information correct? (y/n) ").lower()
    return response
def make_summary(t):
    print("Shift Summary:")
    print(tabulate(t))


def get_input():
    while True:
        date = input("Shift Date (xx-xx-xxx): ").strip()
        if re.search("^[0-9]{2}\-[0-9]{2}\-[0-9]{4}$", date):
            break
        else:
            print("Please use the right format!")
            pass
    operator_name = input("Name: ").strip()
    while True:
        try:
            produced = int(input("How many parts produced? "))
        except ValueError:
            pass
        else:
            break
    while True:
        try:
            scrapped = int(input("How many parts scrapped? "))
        except ValueError:
            pass
        else:
            break

    return date, operator_name, produced, scrapped

def calculate(p, s):
    scrap_rate = (s / p) * 100
    scrap_rate = round(scrap_rate)
    return scrap_rate

def calculate_good(p, s):
    good_parts = p - s
    return good_parts

if __name__ == "__main__":
    main()
