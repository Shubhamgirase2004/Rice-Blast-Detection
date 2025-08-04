def predict_rice_blast(df):
    def is_risky(row):
        return (
            22 <= row["Temp"] <= 28 and
            row["Humidity"] >= 85 and
            row["Rain"] >= 0.1 and
            row["CloudCover"] >= 90
        )

    df["Risk"] = df.apply(is_risky, axis=1).astype(int)
    return df
