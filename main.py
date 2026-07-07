from api import fetch_covid_data
from export import save_to_csv
from analysis import show_global_statistics
from visualization import create_dashboard


def main():

    print("=" * 50)
    print("        COVID-19 Data Dashboard")
    print("=" * 50)

    df = fetch_covid_data()

    if df is not None:

        print("\nFirst 5 Records:\n")
        print(df.head())

        save_to_csv(df)

        show_global_statistics(df)

        country = input(
            "\nEnter country for historical trend (Example: India, USA, Japan): "
        ).strip()

        if country == "":
            country = "India"

        create_dashboard(df, country)

    else:
        print("❌ Failed to fetch COVID-19 data.")


if __name__ == "__main__":
    main()