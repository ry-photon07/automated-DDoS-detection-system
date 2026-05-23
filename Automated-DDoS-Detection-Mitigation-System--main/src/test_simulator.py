import pandas as pd
import numpy as np
import joblib
from tensorflow.keras.models import load_model

# 1. LOAD MODELS
print("Loading Hybrid Models...")
xgb_model = joblib.load('models/xgboost_model.pkl')
lstm_model = load_model('models/lstm_model.h5')

# 2. LOAD SIMULATED DATA
SIM_DATA_PATH = "dataset/raw/ddos_simulation.pcap_Flow.csv"
df_sim = pd.read_csv(SIM_DATA_PATH)

# 3. PREPROCESSING (Feature Alignment)
# We must drop non-numeric metadata that wasn't used in training
metadata_cols = ['Flow ID', 'Src IP', 'Src Port', 'Dst IP', 'Dst Port', 'Timestamp', 'Label']
# Ensure we only keep columns that exist in the dataframe
cols_to_drop = [c for c in metadata_cols if c in df_sim.columns]
X_sim = df_sim.drop(columns=cols_to_drop)

# IMPORTANT: If your training used a Scaler (StandardScaler/MinMaxScaler), 
# you should load it here. Example: 
# scaler = joblib.load('models/scaler.pkl')
# X_sim = scaler.transform(X_sim)

X_values = X_sim.values

# 4. RUN HYBRID PREDICTION
print(f"Analyzing {len(X_values)} simulated flows...")

# XGBoost Probabilities
xgb_probs = xgb_model.predict_proba(X_values)[:, 1]

# LSTM Probabilities (Reshape to 3D)
X_lstm = np.reshape(X_values, (X_values.shape[0], 1, X_values.shape[1]))
lstm_probs = lstm_model.predict(X_lstm).flatten()

# Hybrid Fusion (60/40 Weight)
hybrid_scores = (0.6 * xgb_probs) + (0.4 * lstm_probs)
predictions = (hybrid_scores > 0.5).astype(int)

# 5. OUTPUT RESULTS
df_sim['Hybrid_Score'] = hybrid_scores
df_sim['Detection_Result'] = ['ATTACK' if p == 1 else 'BENIGN' for p in predictions]

print("\n--- SIMULATION TEST RESULTS ---")
print(df_sim[['Flow ID', 'Hybrid_Score', 'Detection_Result']])

# Save the results
df_sim.to_csv('simulation_results.csv', index=False)
print("\nResults saved to 'simulation_results.csv'")