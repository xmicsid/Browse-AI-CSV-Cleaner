import pandas as pd
from datetime import datetime

def clean_csv(file_obj):
    df = pd.read_csv(file_obj)

    # Drop missing values in required columns
    df.dropna(subset=["Event Name", "Event URL", "CityState", "Date"], inplace=True)

    # Rename columns if needed
    df.rename(columns={
        "Event Name": "Event Name",
        "Event URL": "Event URL",
        "CityState": "CityState",
        "Date": "Start Date"
    }, inplace=True)

    # Split CityState into City and State
    city_state_split = df["CityState"].str.split("\n", expand=True)
    df["City"] = city_state_split[0].str.title().str.strip()
    df["State"] = city_state_split[1].str.title().str.strip()

    # Format Start Date
    def format_date(value):
        try:
            return datetime.strptime(value.strip(), "%b %d").strftime("%d-%b")
        except:
            return value

    df["Start Date"] = df["Start Date"].apply(format_date)

    # Reorder columns
    final_df = df[["Event Name", "Event URL", "City", "State", "Start Date"]].copy()
    final_df["Industry"] = ""

    return final_df
