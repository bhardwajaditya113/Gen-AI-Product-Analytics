from day10_product_ops_utils import load_events

events = load_events()
trace_columns = ["event_id", "student_id", "feature", "prompt_version", "latency_ms", "cost_inr", "risk_flag", "human_review"]
print("\nSample production trace")
print(events[trace_columns].head(10).to_string(index=False))
print("\nCost by feature")
print(events.groupby("feature")["cost_inr"].agg(["count", "mean", "sum"]).round(2).to_string())
