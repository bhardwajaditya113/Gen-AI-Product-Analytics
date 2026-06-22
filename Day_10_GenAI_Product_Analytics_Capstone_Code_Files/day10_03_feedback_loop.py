from day10_product_ops_utils import improvement_themes, load_events

themes = improvement_themes(load_events())
print("\nFeedback themes from learner AI events")
print(themes.to_string(index=False))
print("\nProduct action: pick the top theme, write a test case, then improve the prompt or tool.")
