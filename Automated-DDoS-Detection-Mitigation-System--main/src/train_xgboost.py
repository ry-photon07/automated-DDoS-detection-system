import pandas as pd
import xgboost as xgb
import pickle
from sklearn.model_selection import train_test_split

df = pd.read_csv("dataset/processed/traffic_processed.csv")
# df = pd.read_csv("dataset/captured/traffic_pro2019.csv")


X = df.drop('Label', axis=1)
y = df['Label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = xgb.XGBClassifier(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1
)

model.fit(X_train, y_train)

pickle.dump(model, open("models/xgboost_model.pkl", "wb"))
print("✅ XGBoost model trained")
