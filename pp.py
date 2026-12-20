
import csv

rows = [["name", "marks"], ["ali", 85], ["sana", 92]]

with open("marks.csv", "w", newline="") as f:
    write = csv.writer(f)
    write.writerows(rows)

with open("marks.csv", "r", newline="") as f:
    for row in csv.DictReader(f):
        print(row["name"], "scored", row["marks"])
