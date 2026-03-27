import os
import json
from db_connection import get_connection

connection = get_connection()
cursor = connection.cursor()

# ✅ FIXED PATH
path = r"C:\Users\rspat\Desktop\Lab-Mentix\PhonePe_Transaction_Project\data\aggregated\insurance\country\india\state"

print("Path exists:", os.path.exists(path))

for state in os.listdir(path):
    state_path = os.path.join(path, state)

    for year in os.listdir(state_path):
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):
            if file.endswith(".json"):
                quarter = int(file.replace(".json", ""))
                file_path = os.path.join(year_path, file)

                with open(file_path) as f:
                    data = json.load(f)

                # ✅ SAFE CHECK
                if data.get("data") is not None:
                    if data["data"].get("insuranceData") is not None:

                        for item in data["data"]["insuranceData"]:
                            try:
                                count = item["paymentInstruments"][0]["count"]
                                amount = item["paymentInstruments"][0]["amount"]

                                cursor.execute("""
                                INSERT INTO aggregated_insurance
                                (state, year, quarter, amount, count)
                                VALUES (%s,%s,%s,%s,%s)
                                """, (state, year, quarter, amount, count))

                            except:
                                continue

connection.commit()
cursor.close()
connection.close()

print("✅ Aggregated Insurance Data Loaded")