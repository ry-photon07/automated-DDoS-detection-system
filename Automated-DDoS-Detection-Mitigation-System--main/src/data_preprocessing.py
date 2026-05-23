import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess():
    df1 = pd.read_csv("dataset/raw/CICIDS2017.csv")
    df2 = pd.read_csv("dataset/raw/CICDDoS2019.csv")

    df = pd.concat([df1, df2], axis=0)

    df = df.dropna()
    df["Label"] = df["Label"].astype(str).str.strip().str.lower().apply(
        lambda x: 0 if x == "benign" else 1
    )

    features = df.drop('Label', axis=1)
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features)

    processed = pd.DataFrame(
        features_scaled,
        columns=features.columns
    )
    processed['Label'] = df['Label'].values

    processed.to_csv("dataset/processed/traffic_processed.csv", index=False)

if __name__ == "__main__":
    preprocess()
