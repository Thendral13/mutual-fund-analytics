import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)
data = response.json()

# NAV history data
nav_df = pd.DataFrame(data["data"])

# Save as CSV
nav_df.to_csv("data/raw/hdfc_top100_nav.csv", index=False)

print("CSV saved successfully!")
print(nav_df.head())