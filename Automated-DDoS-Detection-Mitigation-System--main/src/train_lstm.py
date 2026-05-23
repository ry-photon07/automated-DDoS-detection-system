import pandas as pd
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.model_selection import train_test_split

df = pd.read_csv("dataset/processed/traffic_processed.csv")
# df = pd.read_csv("dataset/captured/traffic_pro2019.csv")


X = df.drop('Label', axis=1).values
y = df['Label'].values

X = X.reshape(X.shape[0], 1, X.shape[1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = Sequential([
    LSTM(64, input_shape=(1, X.shape[2])),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=5, batch_size=64)

model.save("models/lstm_model.h5")
print("✅ LSTM model trained")
