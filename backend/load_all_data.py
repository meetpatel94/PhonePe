import os
import json
from db_connection import get_connection

connection = get_connection()
cursor = connection.cursor()

# =========================================================
# ✅ Aggregated User (India Level - Brand Data)
# =========================================================

user_path = r"C:\Users\rspat\Desktop\Lab-Mentix\PhonePe_Transaction_Project\data\aggregated\user\country\india"

print("User Path exists:", os.path.exists(user_path))

for year in os.listdir(user_path):
    year_path = os.path.join(user_path, year)

    for file in os.listdir(year_path):
        if file.endswith(".json"):
            quarter = int(file.replace(".json", ""))
            file_path = os.path.join(year_path, file)

            with open(file_path) as f:
                data = json.load(f)

            # ✅ SAFE CHECK
            if data.get("data") is not None:
                if data["data"].get("usersByDevice") is not None:

                    for i in data["data"]["usersByDevice"]:
                        try:
                            brand = i.get("brand", "")
                            count = i.get("count", 0)
                            percentage = i.get("percentage", 0)

                            cursor.execute("""
                                INSERT INTO aggregated_user
                                (state, year, quarter, brand, user_count, percentage)
                                VALUES (%s, %s, %s, %s, %s, %s)
                            """, ("india", year, quarter, brand, count, percentage))

                        except:
                            continue


# =========================================================
# ✅ Aggregated Insurance (India Level)
# =========================================================

insurance_path = r"C:\Users\rspat\Desktop\Lab-Mentix\PhonePe_Transaction_Project\data\aggregated\insurance\country\india"

print("Insurance Path exists:", os.path.exists(insurance_path))

for year in os.listdir(insurance_path):
    year_path = os.path.join(insurance_path, year)

    for file in os.listdir(year_path):
        if file.endswith(".json"):
            quarter = int(file.replace(".json", ""))
            file_path = os.path.join(year_path, file)

            with open(file_path) as f:
                data = json.load(f)

            # ✅ SAFE CHECK
            if data.get("data") is not None:
                if data["data"].get("transactionData") is not None:

                    for i in data["data"]["transactionData"]:
                        name = i.get("name", "")

                        instruments = i.get("paymentInstruments", [])

                        for inst in instruments:
                            try:
                                count = inst.get("count", 0)
                                amount = inst.get("amount", 0)

                                cursor.execute("""
                                    INSERT INTO aggregated_insurance
                                    (state, year, quarter, insurance_type, insurance_count, insurance_amount)
                                    VALUES (%s, %s, %s, %s, %s, %s)
                                """, ("india", year, quarter, name, count, amount))

                            except:
                                continue


connection.commit()
cursor.close()
connection.close()

print("✅ All Aggregated India-Level Data Inserted Successfully")