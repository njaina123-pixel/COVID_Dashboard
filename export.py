import os


def save_to_csv(df):
    """
    Save the DataFrame to the data folder as a CSV file.
    """

    os.makedirs("data", exist_ok=True)

    file_path = "data/covid_data.csv"

    df.to_csv(file_path, index=False)

    print(f"✅ Data saved successfully to: {file_path}")