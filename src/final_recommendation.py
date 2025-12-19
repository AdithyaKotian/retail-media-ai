import pandas as pd

kpis = pd.read_csv("outputs/kpi_summary.csv")

best_revenue = kpis.loc[kpis["total_revenue"].idxmax()]
best_roi = kpis.loc[kpis["roi"].idxmax()]

# Balanced policy = middle ground
balanced_policy = kpis[kpis["policy"] == "balanced"].iloc[0]

print("\nFINAL RECOMMENDATION\n")

print("Best for Revenue Growth:")
print(best_revenue, "\n")

print("Best for Advertiser ROI:")
print(best_roi, "\n")

print("Recommended Default Strategy (Sustainable):")
print(balanced_policy)

