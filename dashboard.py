import csv

safe_count = 0
theft_count = 0
total_records = 0

with open("vehicle_log.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:

        if len(row) < 4:
            continue

        total_records += 1

        status = row[3]

        if status == "SAFE":
            safe_count += 1

        elif status == "THEFT ALERT":
            theft_count += 1

print("\n========== DASHBOARD ==========")

print("Total Records :", total_records)

print("SAFE Records :", safe_count)

print("THEFT ALERT Records :", theft_count)

print("==============================")