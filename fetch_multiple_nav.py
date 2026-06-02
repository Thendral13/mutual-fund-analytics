import requests
import pandas as pd

schemes = {
    "SBI Bluechip":119551,
    "ICICI Bluechip":120503,
    "Nippon Large Cap":118632,
    "Axis Bluechip":119092,
    "Kotak Bluechip":120841
}

for name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    data = response.json()

    df = pd.DataFrame(data["data"])

    filename = name.replace(" ","_") + ".csv"

    df.to_csv(
        f"data/raw/{filename}",
        index=False
    )

    print(f"Saved {filename}")