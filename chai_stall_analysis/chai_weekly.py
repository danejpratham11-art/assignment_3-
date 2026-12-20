
import csv
from collections import defaultdict

weekly_revenue = defaultdict(int)
weekly_cups = defaultdict(list)

with open("chai_sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        from datetime import datetime

        current_date = datetime.strptime(row["date"], "%d/%m/%Y").date()
        week = (current_date - datetime(2026, 1, 1).date()).days // 7 + 1

        cups = int(row["cups_sold"])
        revenue = int(row["revenue_inr"])

        if week <= 8:
            weekly_revenue[week] += revenue
            weekly_cups[week].append(cups)

for week in range(1, 9):
    average_cups = sum(weekly_cups[week]) / len(weekly_cups[week])

    print("Week", week)
    print("Revenue:", weekly_revenue[week])
    print("Average Cups:", round(average_cups, 2))
