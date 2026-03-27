import os
import json
from db_connection import get_connection

connection = get_connection()
cursor = connection.cursor()

# ✅ FIXED ABSOLUTE PATH
path = r"C:\Users\rspat\Desktop\Lab-Mentix\PhonePe_Transaction_Project\data\map\insurance\hover\country\india"

print("Path exists:", os.path.exists(path))

for year in os.listdir(path):
    year_path = os.path.join(path, year)
    
    for file in os.listdir(year_path):
        if file.endswith(".json"):
            quarter = int(file.replace(".json", ""))
            file_path = os.path.join(year_path, file)

            with open(file_path) as f:
                data = json.load(f)

            # ✅ SAFE CHECK
            if data.get("data") is not None:
                if data["data"].get("hoverDataList") is not None:

                    for i in data["data"]["hoverDataList"]:
                        try:
                            district = i.get("name", "")

                            metrics = i.get("metric", [])

                            for m in metrics:
                                count = m.get("count", 0)
                                amount = m.get("amount", 0)

                                cursor.execute("""
                                    INSERT INTO map_insurance
                                    (state, district, year, quarter, insurance_count, insurance_amount)
                                    VALUES (%s, %s, %s, %s, %s, %s)
                                """, ("india", district, year, quarter, count, amount))

                        except:
                            continue

connection.commit()
cursor.close()
connection.close()

print("✅ Map Insurance Data Inserted Successfully")