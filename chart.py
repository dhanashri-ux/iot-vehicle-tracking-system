import csv
import matplotlib.pyplot as plt

safe_count = 0
theft_count = 0

with open("vehicle_log.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:

        if len(row) < 4:
            continue

        status = row[3]

        if status == "SAFE":
            safe_count += 1

        elif status == "THEFT ALERT":
            theft_count += 1

categories = ["SAFE", "THEFT ALERT"]
values = [safe_count, theft_count]

plt.figure(figsize=(6,4))
plt.bar(categories, values)

plt.title("Vehicle Security Dashboard")
plt.xlabel("Status")
plt.ylabel("Count")

plt.savefig("vehicle_report.png")

plt.show()

print("Chart Saved as vehicle_report.png")
