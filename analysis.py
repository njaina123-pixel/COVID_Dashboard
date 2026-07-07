import pandas as pd


def show_global_statistics(df):
    """
    Display global COVID-19 statistics.
    """

    total_cases = df["cases"].sum()
    total_deaths = df["deaths"].sum()
    total_recovered = df["recovered"].sum()
    total_active = df["active"].sum()
    total_tests = df["tests"].sum()

    print("\n" + "=" * 60)
    print("           🌍 GLOBAL COVID-19 STATISTICS")
    print("=" * 60)

    print(f"Total Cases       : {total_cases:,}")
    print(f"Total Deaths      : {total_deaths:,}")
    print(f"Total Recovered   : {total_recovered:,}")
    print(f"Active Cases      : {total_active:,}")
    print(f"Total Tests       : {total_tests:,}")

    print("=" * 60)