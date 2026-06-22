from day10_product_ops_utils import load_events

events = load_events()
print("\nDay 10 AI product event log")
print(events.head(8).to_string(index=False))
print("\nEvents by feature")
print(events["feature"].value_counts().to_string())
print("\nRisk and review view")
print(events.groupby(["risk_flag", "human_review"]).size().rename("events").to_string())
