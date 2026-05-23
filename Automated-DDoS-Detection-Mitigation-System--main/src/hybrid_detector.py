import numpy as np
import pickle
import tensorflow as tf

# Load models
xgb_model = pickle.load(open("models/xgboost_model.pkl", "rb"))
lstm_model = tf.keras.models.load_model("models/lstm_model.h5")

def hybrid_predict(sample_df):
    """
    sample_df: Pandas DataFrame with shape (1, num_features)
    """

    # ---- XGBoost Prediction ----
    xgb_prob = xgb_model.predict_proba(sample_df)[0][1]

    # ---- LSTM Prediction ----
    sample_np = sample_df.values          # DataFrame → NumPy
    sample_np = sample_np.reshape(1, 1, -1)  # (batch, timesteps, features)

    lstm_prob = lstm_model.predict(sample_np, verbose=0)[0][0]

    # ---- Hybrid Decision ----
    final_score = 0.6 * xgb_prob + 0.4 * lstm_prob

    return final_score
