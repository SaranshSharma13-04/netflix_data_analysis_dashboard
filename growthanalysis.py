import pandas as pd
df=pd.read_csv("data/NetFlix.csv")
grwoth_of_netflix_over_years=df['release_year'].value_counts().sort_index()
print(grwoth_of_netflix_over_years)
import matplotlib.pyplot as plt
plt.title('growth of nextflix over years')
plt.ylabel('years')
plt.xlabel('content growth over years')
plt.scatter( grwoth_of_netflix_over_years.index , grwoth_of_netflix_over_years.values)
plt.savefig("charts/growth.png", dpi=300, bbox_inches="tight")
plt.show()