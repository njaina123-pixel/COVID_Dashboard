import requests
import pandas as pd

# API URL
API_URL = "https://disease.sh/v3/covid-19/countries"


def fetch_covid_data():
    """
    Fetch COVID-19 data from the API and return it as a Pandas DataFrame.
    """

    try:
        response = requests.get(API_URL)
        response.raise_for_status()  # Raises an error if the request fails

        data = response.json()

        df = pd.DataFrame(data)

        print("✅ COVID-19 data fetched successfully!")

        return df

    except requests.exceptions.RequestException as e:
        print("❌ Error fetching data:")
        print(e)

        return None
    
def fetch_historical_data(country="India", days=30):
    """
    Fetch historical COVID-19 data for a specific country.
    """

    url = f"https://disease.sh/v3/covid-19/historical/{country}?lastdays={days}"

    try:
        response = requests.get(url)

        response.raise_for_status()

        data = response.json()

        return data["timeline"]["cases"]

    except requests.exceptions.RequestException as e:

        print("❌ Error fetching historical data.")

        print(e)

        return None