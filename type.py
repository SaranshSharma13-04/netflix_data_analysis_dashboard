import pandas as pd
df=pd.read_csv("data/NetFlix.csv")
counts = df['type'].value_counts()
print ("Movies:", counts['Movie'])
print("TV Shows" , counts['TV Show'])
if counts['Movie']> counts['TV Show']:
    print("movies are preffered more on netflix")
else :
    print("tv shows are preffered more on netflix")

print (counts['Movie']-counts['TV Show'])
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 6))

plt.bar(
    counts.index,
    counts.values
)

plt.title("Netflix Content Type Distribution")

plt.xlabel("Content Type")

plt.ylabel("Number of Content Titles")

plt.tight_layout()


# Save chart for dashboard
plt.savefig(
    "charts/type.png",
    dpi=300,
    bbox_inches="tight"
)
plt.savefig("charts/type.png", dpi=300, bbox_inches="tight")

plt.show()