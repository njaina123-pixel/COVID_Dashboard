import os
import matplotlib.pyplot as plt
import seaborn as sns
from api import fetch_historical_data


def create_dashboard(df, country="India"):
    """
    Create a COVID-19 Dashboard with:
    1. Top 10 Countries by Cases
    2. Top 10 Countries by Deaths
    3. Global Distribution Pie Chart
    4. 30-Day Historical Trend
    """

    sns.set_style("whitegrid")

    # Create charts folder if it doesn't exist
    os.makedirs("charts", exist_ok=True)

    # Global Statistics
    total_recovered = df["recovered"].sum()
    total_active = df["active"].sum()
    total_deaths = df["deaths"].sum()

    # Top 10 Countries
    top_cases = df.sort_values(by="cases", ascending=False).head(10)
    top_deaths = df.sort_values(by="deaths", ascending=False).head(10)

    # Create Dashboard
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))

    fig.suptitle(
        "COVID-19 DATA VISUALIZATION DASHBOARD",
        fontsize=20,
        fontweight="bold"
    )
    last_updated = df["updated"].max()

    fig.text(
    0.99,
    0.98,
    f"Last Updated: {last_updated}",
    ha="right",
    fontsize=10
)

    # =====================================================
    # Top 10 Countries by Cases
    # =====================================================
    sns.barplot(
        data=top_cases,
        x="cases",
        y="country",
        hue="country",
        palette="viridis",
        legend=False,
        ax=axes[0, 0]
    )

    axes[0, 0].set_title("Top 10 Countries by Cases")
    axes[0, 0].set_xlabel("Cases")
    axes[0, 0].set_ylabel("Country")

    # =====================================================
    # Top 10 Countries by Deaths
    # =====================================================
    sns.barplot(
        data=top_deaths,
        x="deaths",
        y="country",
        hue="country",
        palette="Reds_r",
        legend=False,
        ax=axes[0, 1]
    )

    axes[0, 1].set_title("Top 10 Countries by Deaths")
    axes[0, 1].set_xlabel("Deaths")
    axes[0, 1].set_ylabel("Country")

    # =====================================================
    # Global Distribution Pie Chart
    # =====================================================
    axes[1, 0].pie(
        [total_recovered, total_active, total_deaths],
        labels=["Recovered", "Active", "Deaths"],
        autopct="%1.1f%%",
        startangle=90
    )

    axes[1, 0].set_title("Global COVID Distribution")

    # =====================================================
    # 30-Day Historical Trend
    # =====================================================
    history = fetch_historical_data(country, 30)

    if history:

        dates = list(history.keys())
        cases = list(history.values())

        axes[1, 1].plot(
            dates,
            cases,
            marker="o",
            linewidth=2
        )

        axes[1, 1].set_title(f"{country} - Last 30 Days COVID Cases")
        axes[1, 1].set_xlabel("Date")
        axes[1, 1].set_ylabel("Cases")

        axes[1, 1].tick_params(axis="x", rotation=45)

    else:

        axes[1, 1].text(
            0.5,
            0.5,
            "No historical data available",
            ha="center",
            va="center",
            fontsize=14
        )

        axes[1, 1].set_title("Historical Trend")

    # Adjust layout
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    # Save dashboard
    plt.savefig("charts/covid_dashboard.png", dpi=300)

    # Display dashboard
    plt.show()

    print("✅ Dashboard saved successfully!")