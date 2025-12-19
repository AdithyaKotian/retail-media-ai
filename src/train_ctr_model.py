import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

# -----------------------------
# 1. LOAD DATA
# -----------------------------
users = pd.read_csv("data/users.csv")
ads = pd.read_csv("data/ads.csv")
advertisers = pd.read_csv("data/advertisers.csv")
impressions = pd.read_csv("data/impressions.csv")

# -----------------------------
# 2. MERGE ADS WITH ADVERTISERS
# (so each ad knows its category)
# -----------------------------
ads = ads.merge(
    advertisers[["advertiser_id", "product_category"]],
    on="advertiser_id",
    how="left"
)

# -----------------------------
# 3. MERGE IMPRESSIONS WITH USERS
# -----------------------------
df = impressions.merge(users, on="user_id", how="left")

# -----------------------------
# 4. ASSIGN A RANDOM AD TO EACH IMPRESSION
# (training simulation)
# -----------------------------
df["ad_id"] = np.random.choice(ads["ad_id"], size=len(df))

# -----------------------------
# 5. MERGE ASSIGNED ADS
# -----------------------------
df = df.merge(ads, on="ad_id", how="left")

# -----------------------------
# 6. FEATURE ENGINEERING
# -----------------------------

# Category relevance (very important signal)
df["category_match"] = (
    df["interest_category"] == df["product_category"]
).astype(int)

# -----------------------------
# 7. SIMULATE CLICK LABELS
# (industry-realistic behavior)
# -----------------------------
np.random.seed(42)

click_probability = (
    df["historical_ctr"] * 0.7 +
    df["category_match"] * 0.05 +
    np.random.uniform(0, 0.03, size=len(df))
)

df["clicked"] = (np.random.rand(len(df)) < click_probability).astype(int)

# -----------------------------
# 8. PREPARE TRAINING DATA
# -----------------------------
features = df[[
    "bid_amount",
    "historical_ctr",
    "category_match"
]]

labels = df["clicked"]

# -----------------------------
# 9. TRAIN / TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    features,
    labels,
    test_size=0.3,
    random_state=42
)

# -----------------------------
# 10. TRAIN MODEL
# -----------------------------
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# -----------------------------
# 11. EVALUATION
# -----------------------------
test_preds = model.predict_proba(X_test)[:, 1]
auc = roc_auc_score(y_test, test_preds)

print(f"CTR Model AUC: {auc:.3f}")

# -----------------------------
# 12. GENERATE CTR PREDICTIONS
# (for auction engine)
# -----------------------------
df["predicted_ctr"] = model.predict_proba(features)[:, 1]

# -----------------------------
# 13. SAVE OUTPUT FOR NEXT PHASE
# -----------------------------
output_cols = [
    "impression_id",
    "user_id",
    "ad_id",
    "advertiser_id",
    "bid_amount",
    "predicted_ctr",
    "conversion_value"
]

df[output_cols].to_csv(
    "data/impression_predictions.csv",
    index=False
)

print("Saved: data/impression_predictions.csv")
