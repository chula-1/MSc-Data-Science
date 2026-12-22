from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# UNIT 5: EBOLA EXPLORATORY DATA ANALYSIS

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "Output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load cleaned dataset
df = pd.read_csv(
    OUTPUT_DIR / "ebola_cleaned.csv",
    parse_dates=["date"]
)

print("=" * 65)
print("UNIT 5: EBOLA EXPLORATORY DATA ANALYSIS")
print("=" * 65)

print(f"\nTotal records: {len(df):,}")
print(f"Unique indicators: {df['indicator'].nunique()}")
print(f"Unique country labels: {df['country'].nunique()}")
print(f"First reporting date: {df['date'].min():%Y-%m-%d}")
print(f"Last reporting date: {df['date'].max():%Y-%m-%d}")

# Visualisation settings
plt.rcParams.update({
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False
})

# 2. REPORTING COVERAGE BY COUNTRY LABEL

country_summary = df["country"].value_counts()

print("\n1. Reporting Records by Country Label")
print(country_summary)

fig, ax = plt.subplots(figsize=(12, 7))

country_summary.sort_values().plot(
    kind="barh",
    color="#2878B5",
    ax=ax
)

ax.set_title(
    "Ebola Reporting Records by Country Label",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Number of Reporting Records")
ax.set_ylabel("Country Label")
ax.grid(axis="x", alpha=0.2)

fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "01_Reporting_Coverage.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# 3. SELECT COUNTRIES AND INDICATORS

countries = [
    "Guinea",
    "Liberia",
    "Sierra Leone"
]

colours = {
    "Guinea": "#2878B5",
    "Liberia": "#D97706",
    "Sierra Leone": "#228B22"
}

cases_indicator = (
    "Cumulative number of confirmed, "
    "probable and suspected Ebola cases"
)

deaths_indicator = (
    "Cumulative number of confirmed, "
    "probable and suspected Ebola deaths"
)

indicator_text = df["indicator"].str.strip().str.casefold()

cases = df[
    (indicator_text == cases_indicator.casefold())
    & df["country"].isin(countries)
].copy()

deaths = df[
    (indicator_text == deaths_indicator.casefold())
    & df["country"].isin(countries)
].copy()

if cases.empty or deaths.empty:
    raise ValueError(
        "Expected Ebola indicators were not found. "
        "Check the indicator names in the dataset."
    )

# Validate uniqueness before plotting
for name, dataset in [
    ("Cases", cases),
    ("Deaths", deaths)
]:
    if dataset.duplicated(
        subset=["country", "date"]
    ).any():
        raise ValueError(
            f"{name}: multiple observations found "
            "for the same country and date."
        )

cases = cases.sort_values(["country", "date"])
deaths = deaths.sort_values(["country", "date"])

print("\n2. Selected Epidemiological Records")
print(f"Cumulative case records: {len(cases):,}")
print(f"Cumulative death records: {len(deaths):,}")

# 4. CUMULATIVE EBOLA CASES OVER TIME

fig, ax = plt.subplots(figsize=(13, 7))

for country in countries:

    subset = cases[cases["country"] == country]

    if not subset.empty:
        ax.plot(
            subset["date"],
            subset["value"],
            label=country,
            color=colours[country],
            linewidth=2
        )

ax.set_title(
    "Cumulative Ebola Cases Over Time",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Reporting Date")
ax.set_ylabel("Cumulative Reported Cases")
ax.legend()
ax.grid(alpha=0.2)

fig.autofmt_xdate()
fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "02_Cumulative_Ebola_Cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# 5. CUMULATIVE EBOLA DEATHS OVER TIME

fig, ax = plt.subplots(figsize=(13, 7))

for country in countries:

    subset = deaths[deaths["country"] == country]

    if not subset.empty:
        ax.plot(
            subset["date"],
            subset["value"],
            label=country,
            color=colours[country],
            linewidth=2
        )

ax.set_title(
    "Cumulative Ebola Deaths Over Time",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Reporting Date")
ax.set_ylabel("Cumulative Reported Deaths")
ax.legend()
ax.grid(alpha=0.2)

fig.autofmt_xdate()
fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "03_Cumulative_Ebola_Deaths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# 6. LATEST REPORTED CUMULATIVE CASES

latest_cases = (
    cases.sort_values("date")
    .groupby("country", as_index=False)
    .tail(1)
    .sort_values("value", ascending=False)
)

print("\n3. Latest Reported Cumulative Cases")

print(
    latest_cases[
        ["country", "date", "value"]
    ].to_string(index=False)
)

fig, ax = plt.subplots(figsize=(10, 7))

bars = ax.bar(
    latest_cases["country"],
    latest_cases["value"],
    color=[
        colours[country]
        for country in latest_cases["country"]
    ]
)

ax.set_title(
    "Latest Reported Cumulative Ebola Cases",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Country")
ax.set_ylabel("Cumulative Reported Cases")
ax.grid(axis="y", alpha=0.2)
ax.margins(y=0.2)

labels = [
    f"{value:,.0f}\n{date:%Y-%m-%d}"
    for value, date in zip(
        latest_cases["value"],
        latest_cases["date"]
    )
]

ax.bar_label(
    bars,
    labels=labels,
    padding=4
)

fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "04_Latest_Cumulative_Cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# 7. EXPORT ANALYTICAL RESULTS

latest_deaths = (
    deaths.sort_values("date")
    .groupby("country", as_index=False)
    .tail(1)
)

print("\n4. Latest Reported Cumulative Deaths")

print(
    latest_deaths[
        ["country", "date", "value"]
    ].to_string(index=False)
)

latest_cases.to_csv(
    OUTPUT_DIR / "latest_cumulative_cases.csv",
    index=False
)

latest_deaths.to_csv(
    OUTPUT_DIR / "latest_cumulative_deaths.csv",
    index=False
)

print("\n" + "=" * 65)
print("EXPLORATORY DATA ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 65)

print(f"\nVisualisations and results saved to: {OUTPUT_DIR}")