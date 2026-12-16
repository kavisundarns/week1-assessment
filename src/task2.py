import csv
import json
import os
import requests

from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("API_KEY")

print("--- Environment Setup ---")
print("API key loaded:", bool(api_key))

with open(
    DATA_DIR / "employees.csv",
    "r",
    encoding="utf-8-sig"
) as file:

    employees = list(csv.DictReader(file))

for emp in employees:
    emp["id"] = int(emp["id"])
    emp["salary"] = int(emp["salary"])

with open(
    DATA_DIR / "employees.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(employees, file, indent=4)

print("\n--- CSV to JSON ---")
print("employees.json created successfully")

high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]

with open(
    DATA_DIR / "high_earners.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "id",
            "name",
            "department",
            "salary",
            "city"
        ]
    )

    writer.writeheader()
    writer.writerows(high_earners)

print("\n--- High Earners ---")

print(
    f"Rows read: {len(employees)} | "
    f"High earners: {len(high_earners)}"
)

for emp in high_earners:
    print(emp["name"], "-", emp["salary"])

BASE_URL = "https://jsonplaceholder.typicode.com"

print("\n--- REST API ---")

try:

    response = requests.get(
        f"{BASE_URL}/users",
        timeout=5
    )

    response.raise_for_status()

    users = response.json()

    print("Status Code:", response.status_code)

    for user in users[:3]:

        print(
            f"{user.get('id')} - "
            f"{user.get('name')} - "
            f"{user.get('email')}"
        )

    parsed_users = []

    for user in users:

        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get(
                "address", {}
            ).get("city"),
            "company": user.get(
                "company", {}
            ).get("name")
        })

    with open(
        DATA_DIR / "users.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(parsed_users, file, indent=4)

    print("\n--- Nested JSON ---")

    print("First user city:", parsed_users[0]["city"])
    print("First user company:", parsed_users[0]["company"])
    print("users.json created successfully")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

print("\n--- 404 Error Handling ---")

try:

    response = requests.get(
        f"{BASE_URL}/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

    else:
        response.raise_for_status()
        print("Status Code:", response.status_code)

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

finally:
    print("\nAPI transaction finished")