import requests
import pandas as pd
import os

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data["data"])

os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/HDFC_Top100_NAV.csv",
    index=False
)

print(df.head())