import pandas as pd
df=pd.read_csv("data/NetFlix.csv")
counts=df['genres'].value_counts()
print("THE MOST POPULAR GENRE ON NETFLIX IS :" ,  counts.idxmax() , "=" , counts.max())
import matplotlib.pyplot as plt
top_10 = counts.head(10)

plt.figure(figsize=(10, 6))

plt.barh(top_10.index[::-1], top_10.values[::-1])

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Content Titles")
plt.ylabel("Genre")

plt.tight_layout()

# Save graph as PNG
plt.savefig("charts/genres.png", dpi=300, bbox_inches="tight")

plt.show()