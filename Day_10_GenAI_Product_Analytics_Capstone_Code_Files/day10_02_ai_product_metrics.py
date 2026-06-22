from day10_product_ops_utils import load_events, product_metrics

metrics = product_metrics(load_events())
print("\nAI product metrics")
for name, value in metrics.items():
    if "rate" in name or "recall" in name:
        print(f"{name}: {value:.1%}")
    elif name == "total_events":
        print(f"{name}: {int(value)}")
    else:
        print(f"{name}: {value:.2f}")
