import csv

with open("results.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row.get("id"), row.get("status"))