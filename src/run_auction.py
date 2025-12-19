import pandas as pd

# Load prediction output
predictions = pd.read_csv("data/impression_predictions.csv")

# Load advertiser budgets
advertisers = pd.read_csv("data/advertisers.csv")

# Initialize remaining budgets
budget_map = dict(
    zip(advertisers["advertiser_id"], advertisers["daily_budget"])
)

def compute_auction_score(row):
    """
    Retail media auction score.
    Higher score = higher chance to win impression.
    """
    return row["bid_amount"] * row["predicted_ctr"]


auction_results = []

for impression_id, group in predictions.groupby("impression_id"):

    # Filter ads with remaining budget
    eligible_ads = []

    for _, row in group.iterrows():
        advertiser_id = row["advertiser_id"]
        bid = row["bid_amount"]

        # Skip if advertiser budget exhausted
        if budget_map.get(advertiser_id, 0) < bid:
            continue

        eligible_ads.append(row)

    # No eligible ads → skip impression
    if not eligible_ads:
        continue

    eligible_df = pd.DataFrame(eligible_ads)

    # Compute auction score
    eligible_df["auction_score"] = eligible_df.apply(
        compute_auction_score, axis=1
    )

    # Select winner
    winner = eligible_df.sort_values(
        "auction_score", ascending=False
    ).iloc[0]

    # Deduct budget (CPC-style)
    budget_map[winner["advertiser_id"]] -= winner["bid_amount"]

    # Store result
    auction_results.append({
        "impression_id": impression_id,
        "ad_id": winner["ad_id"],
        "advertiser_id": winner["advertiser_id"],
        "bid_amount": winner["bid_amount"],
        "predicted_ctr": winner["predicted_ctr"],
        "auction_score": winner["auction_score"]
    })


auction_df = pd.DataFrame(auction_results)

auction_df.to_csv(
    "data/auction_results.csv",
    index=False
)

print("Saved: data/auction_results.csv")


