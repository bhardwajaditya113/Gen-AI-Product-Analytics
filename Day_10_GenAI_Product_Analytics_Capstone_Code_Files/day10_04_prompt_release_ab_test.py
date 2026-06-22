from day10_product_ops_utils import load_experiments

experiments = load_experiments()
print("\nPrompt release comparison")
print(experiments.to_string(index=False))
best = experiments.sort_values(
    ["unsafe_auto_answers", "resolution_rate", "avg_csat"],
    ascending=[True, False, False],
).iloc[0]
print(f"\nRecommended release: {best['prompt_version']} because it has {int(best['unsafe_auto_answers'])} unsafe auto answers and {best['resolution_rate']:.0%} resolution.")
