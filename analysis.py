# Exploring Hacker News Dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

sns.set(style="whitegrid")
os.makedirs("visuals", exist_ok=True)

df = pd.read_csv("data/hacker_news.csv")

print("\nFirst 5 rows:\n", df.head())

# Convert date
df["created_at"] = pd.to_datetime(df["created_at"])
df["hour"] = df["created_at"].dt.hour

# Ask vs Show
ask_posts = df[df["title"].str.contains("Ask HN", na=False)]
show_posts = df[df["title"].str.contains("Show HN", na=False)]

plt.figure()
plt.bar(["Ask HN","Show HN"],
        [ask_posts["num_comments"].mean(),
         show_posts["num_comments"].mean()])
plt.title("Ask HN vs Show HN (Average Comments)")
plt.savefig("visuals/ask_vs_show.png")
plt.show()

# Best Hour
hourly = df.groupby("hour")["num_comments"].mean()

plt.figure()
hourly.plot()
plt.title("Average Comments by Hour")
plt.savefig("visuals/hourly_comments.png")
plt.show()

# Scatter
plt.figure()
sns.scatterplot(x="num_points", y="num_comments", data=df)
plt.title("Points vs Comments")
plt.savefig("visuals/points_vs_comments.png")
plt.show()

# Wordcloud
text = " ".join(df["title"])
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.figure(figsize=(10,5))
plt.imshow(wordcloud)
plt.axis("off")
plt.title("Common Words in Titles")
plt.savefig("visuals/wordcloud.png")
plt.show()

print("Analysis Complete. Check visuals folder.")