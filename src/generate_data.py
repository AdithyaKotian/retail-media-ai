import numpy as np
import pandas as pd

np.random.seed(42)

NUM_USERS = 2000
NUM_ADVERTISERS = 50
NUM_ADS = 500
NUM_IMPRESSIONS = 10000

CATEGORIES = ["electronics", "fashion", "grocery"]

users = pd.DataFrame({
    "user_id": range(1, NUM_USERS + 1),
    "interest_category": np.random.choice(CATEGORIES, NUM_USERS),
    "session_id": np.random.randint(100000, 999999, NUM_USERS)
})

users.to_csv("data/users.csv", index=False)

advertisers = pd.DataFrame({
    "advertiser_id": range(1, NUM_ADVERTISERS + 1),
    "product_category": np.random.choice(CATEGORIES, NUM_ADVERTISERS),
    "daily_budget": np.random.randint(5000, 50000, NUM_ADVERTISERS),
    "target_roi": np.round(np.random.uniform(1.5, 3.5, NUM_ADVERTISERS), 2)
})

advertisers.to_csv("data/advertisers.csv", index=False)

ads = pd.DataFrame({
    "ad_id": range(1, NUM_ADS + 1),
    "advertiser_id": np.random.choice(advertisers["advertiser_id"], NUM_ADS),
    "bid_amount": np.round(np.random.uniform(2, 50, NUM_ADS), 2),
    "historical_ctr": np.round(np.random.uniform(0.01, 0.2, NUM_ADS), 4),
    "conversion_value": np.random.randint(100, 5000, NUM_ADS)
})

ads.to_csv("data/ads.csv", index=False)

impressions = pd.DataFrame({
    "impression_id": range(1, NUM_IMPRESSIONS + 1),
    "user_id": np.random.choice(users["user_id"], NUM_IMPRESSIONS),
    "timestamp": pd.date_range(
        start="2024-01-01",
        periods=NUM_IMPRESSIONS,
        freq="S"
    )
})

impressions.to_csv("data/impressions.csv", index=False)

