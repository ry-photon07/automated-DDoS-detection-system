import shap
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

model = pickle.load(open("models/xgboost_model.pkl", "rb"))

def explain(sample: pd.DataFrame, feature_names):
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(sample)

    # ✅ ALWAYS explain ATTACK class
    if isinstance(shap_values, list):
        shap_vals = shap_values[1][0]
        base_value = explainer.expected_value[1]
    else:
        shap_vals = shap_values[0]
        base_value = explainer.expected_value

    shap_importance = np.abs(shap_vals)
    top_indices = shap_importance.argsort()[-3:][::-1]

    explanations = []
    for idx in top_indices:
        feature = feature_names[idx]
        shap_val = shap_vals[idx]
        if shap_val > 0:
            reason = f"Suspicious traffic behavior detected"
        else:
            reason = f"Feature shows benign behavior"
        explanations.append(
            f"{reason} (Feature: {feature}, SHAP value: {round(float(shap_val), 4)})"
        )

    # ---------- PLOTS ----------
    os.makedirs("shap_outputs", exist_ok=True)

    # Bar plot (local importance)
    shap.summary_plot(
        shap_vals.reshape(1, -1),
        sample,
        plot_type="bar",
        show=False
    )
    plt.savefig("shap_outputs/shap_bar.png", bbox_inches="tight")
    plt.clf()

    # Waterfall plot (local explanation)
    shap.plots.waterfall(
        shap.Explanation(
            values=shap_vals,
            base_values=base_value,
            data=sample.iloc[0],
            feature_names=feature_names
        ),
        show=False
    )
    plt.savefig("shap_outputs/shap_waterfall.png", bbox_inches="tight")
    plt.clf()

    return explanations
