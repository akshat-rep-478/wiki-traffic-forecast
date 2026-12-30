import requests
import pandas as pd

def get_views(article, start="20150701", end="20251231"):
    url = (
        "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        f"en.wikipedia/all-access/user/{article}/daily/{start}/{end}"
    )
    headers = {"User-Agent": "akshat-forecasting-project (learning project)"}
    items = requests.get(url, headers=headers, timeout=60).json()["items"]
    df = pd.DataFrame(items)[["timestamp", "views"]]
    df["date"] = pd.to_datetime(df["timestamp"], format="%Y%m%d00")
    return df[["date", "views"]].assign(article=article)

ARTICLES = [
    "Python_(programming_language)",
    "SQL",
    "Machine_learning",
    "ChatGPT",
    "Docker_(software)",
    "Diwali",
    "Cricket_World_Cup",
    "Bitcoin",
]

if __name__ == "__main__":
    frames = []
    for article in ARTICLES:
        try:
            frames.append(get_views(article))
            print("ok:", article)
        except Exception as e:
            print("FAILED:", article, "->", e)

    df = pd.concat(frames, ignore_index=True)
    df.to_csv("data/views.csv", index=False)
    print(df.shape)
    print(df.groupby("article")["views"].agg(["count", "min", "max"]))