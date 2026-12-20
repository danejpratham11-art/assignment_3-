
import csv
import random
from datetime import date, timedelta

random.seed(42)

data = []

start_date = date(2026, 1, 1)

for i in range(60):
    current_date = start_date + timedelta(days=i)

    cups_sold = random.randint(120, 260)
    revenue_inr = cups_sold * 10

    data.append([
        current_date.strftime("%d/%m/%Y"),
        cups_sold,
        revenue_inr
    ])

with open("chai_sales.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "cups_sold", "revenue_inr"])
    writer.writerows(data)

print("Chai sales CSV created successfully!")
print("Total records:", len(data))
