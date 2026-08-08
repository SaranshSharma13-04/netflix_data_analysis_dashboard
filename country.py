import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/NetFlix.csv")

# --------------------------------------------------
# COUNTRY DATA CLEANING
# --------------------------------------------------

# Remove rows where country information is missing
country_df = df.dropna(subset=["country"]).copy()

# Split multiple countries in one row
country_df["country"] = country_df["country"].str.split(",")

# Create one row for each country
country_df = country_df.explode("country")

# Remove extra spaces around country names
country_df["country"] = country_df["country"].str.strip()


# --------------------------------------------------
# COUNTRY COUNTS
# --------------------------------------------------

counts = country_df["country"].value_counts()

print("COUNTRY-WISE CONTENT COUNT")
print("--------------------------")
print(counts)

print("\nTOP 10 COUNTRIES")
print("----------------")
print(counts.head(10))


# --------------------------------------------------
# MOST COMMON COUNTRY
# --------------------------------------------------

print("\nCOUNTRY ASSOCIATED WITH THE MOST CONTENT:")
print(counts.idxmax(), "=", counts.max())


# --------------------------------------------------
# SOME SPECIFIC COUNTRIES
# --------------------------------------------------

countries_to_check = [
    "United States",
    "India",
    "United Kingdom",
    "Japan",
    "South Korea"
]

print("\nSELECTED COUNTRY COUNTS")
print("-----------------------")

for country in countries_to_check:
    print(country, ":", counts.get(country, 0))


# --------------------------------------------------
# TOP 10 COUNTRY GRAPH
# --------------------------------------------------

top_10 = counts.head(10)

plt.figure(figsize=(10, 6))

plt.barh(top_10.index[::-1], top_10.values[::-1])

plt.title("Top 10 Countries Associated With Netflix Content")
plt.xlabel("Number of Content Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig("charts/country.png", dpi=300, bbox_inches="tight")
plt.show()