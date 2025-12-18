import pandas as pd

def load_sample_data():
    return pd.DataFrame({
        "value": [10, 20, 30, 40, 50],
        "category": ["A", "B", "A", "B", "A"],
        "score": [3, 6, 9, 12, 15]
    })

def slow_sum(df):
    total = 0
    for i in range(len(df)):
        total += df.iloc[i]["value"]
    return total

def slow_category_counts(df):
    categories = df["category"].unique()
    counts = {}
    for cat in categories:
        count = 0
        for _, row in df.iterrows():
            if row["category"] == cat:
                count += 1
        counts[cat] = count
    return counts

def slow_normalize(df):
    max_score = df["score"].max()
    df["normalized"] = df["score"] / max_score
    return df

if __name__ == "__main__":
    df = load_sample_data()
    print("Slow Sum:", slow_sum(df))
    print("Category Counts:", slow_category_counts(df))
    print("Normalized DF:")
    print(slow_normalize(df))