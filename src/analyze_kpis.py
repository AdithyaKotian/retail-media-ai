import pandas as pd

results = pd.read_csv("data/policy_results.csv")

# Revenue = sum of bids (CPC-style)
revenue = (
    results
    .groupby("policy")["bid_amount"]
    .sum()
    .reset_index(name="total_revenue")
)

# Expected conversions = predicted_ctr
conversions = (
    results
    .groupby("policy")["predicted_ctr"]
    .sum()
    .reset_index(name="expected_conversions")
)

# Conversion value (business value)
conversion_value = (
    results
    .groupby("policy")["conversion_value"]
    .sum()
    .reset_index(name="total_conversion_value")
)

roi = revenue.merge(conversion_value, on="policy")

roi["roi"] = roi["total_conversion_value"] / roi["total_revenue"]

kpi_summary = (
    revenue
    .merge(conversions, on="policy")
    .merge(conversion_value, on="policy")
    .merge(roi[["policy", "roi"]], on="policy")
)

print("\nKPI SUMMARY\n")
print(kpi_summary)

kpi_summary.to_csv("outputs/kpi_summary.csv", index=False)
print("\nSaved: outputs/kpi_summary.csv")

