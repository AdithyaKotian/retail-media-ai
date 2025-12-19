import pandas as pd
import copy

predictions = pd.read_csv("data/impression_predictions.csv")
advertisers = pd.read_csv("data/advertisers.csv")

BASE_BUDGETS = dict(
    zip(advertisers["advertiser_id"], advertisers["daily_budget"])
)

def revenue_policy(row):
    # Aggressive revenue maximization
    return row["bid_amount"] * row["predicted_ctr"]

def balanced_policy(row):
    # Balance bid and relevance
    return (row["bid_amount"] * 0.7) * (row["predicted_ctr"] * 1.3)

def roi_policy(row):
    # Favor efficiency over raw bid
    return row["predicted_ctr"] * row["conversion_value"]

def run_policy(policy_name, score_fn):
    budget_map = copy.deepcopy(BASE_BUDGETS)
    results = []

    for impression_id, group in predictions.groupby("impression_id"):

        eligible = []
        for _, row in group.iterrows():
            adv = row["advertiser_id"]
            if budget_map.get(adv, 0) >= row["bid_amount"]:
                eligible.append(row)

        if not eligible:
            continue

        eligible_df = pd.DataFrame(eligible)
        eligible_df["score"] = eligible_df.apply(score_fn, axis=1)

        winner = eligible_df.sort_values("score", ascending=False).iloc[0]

        budget_map[winner["advertiser_id"]] -= winner["bid_amount"]

        results.append({
            "policy": policy_name,
            "impression_id": impression_id,
            "advertiser_id": winner["advertiser_id"],
            "ad_id": winner["ad_id"],
            "bid_amount": winner["bid_amount"],
            "predicted_ctr": winner["predicted_ctr"],
            "conversion_value": winner["conversion_value"],
            "score": winner["score"]
        })

    return pd.DataFrame(results)

revenue_df = run_policy("revenue_max", revenue_policy)
balanced_df = run_policy("balanced", balanced_policy)
roi_df = run_policy("roi_focused", roi_policy)

policy_results = pd.concat([revenue_df, balanced_df, roi_df])
policy_results.to_csv("data/policy_results.csv", index=False)

print("Saved: data/policy_results.csv")

