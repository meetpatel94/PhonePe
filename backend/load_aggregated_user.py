import os
import json
from db_connection import get_connection

connection = get_connection()
cursor = connection.cursor()

# ✅ FIXED ABSOLUTE PATH
path = r"C:\Users\rspat\Desktop\Lab-Mentix\PhonePe_Transaction_Project\data\aggregated\user\country\india\state"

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
                    if data["data"].get("aggregated") is not None:

                        try:
                            users = data["data"]["aggregated"].get("registeredUsers", 0)
                            appopens = data["data"]["aggregated"].get("appOpens", 0)

                            cursor.execute("""
                            INSERT INTO aggregated_user
                            (state, year, quarter, registered_users, app_opens)
                            VALUES (%s,%s,%s,%s,%s)
                            """, (state, year, quarter, users, appopens))

                        except:
                            continue

connection.commit()
cursor.close()
connection.close()

print("✅ Aggregated User Data Loaded")