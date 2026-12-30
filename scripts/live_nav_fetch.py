import requests
import pandas as pd
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_FOLDER = os.path.join(PROJECT_ROOT, "data", "raw")

os.makedirs(RAW_FOLDER, exist_ok=True)

funds = {
    "HDFC_Top_100": 119018,
    "SBI_Bluechip": 119598,
    "ICICI_Bluechip": 120586,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 120465,
    "Kotak_Bluechip": 120152
}

for fund_name, scheme_code in funds.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()

        data = response.json()
        nav_data = data.get("data", [])

        df = pd.DataFrame(nav_data)

        if df.empty:
            print(f"No NAV data found for {fund_name}")
            continue

        df["scheme_code"] = scheme_code
        df["fund_name"] = data.get("meta", {}).get("scheme_name", fund_name)

        output_file = os.path.join(
            RAW_FOLDER, f"{fund_name}_Live_NAV.csv"
        )

        df.to_csv(output_file, index=False)

        print(f"{fund_name}: {len(df)} records saved")

    except Exception as error:
        print(f"Error fetching {fund_name}: {error}")

print("NAV data fetching completed.")