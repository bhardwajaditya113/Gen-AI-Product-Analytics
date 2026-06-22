from __future__ import annotations

from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
VIS_DIR = BASE_DIR / "visualizations"


def load_events() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "learner_ai_events.csv")


def load_experiments() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "prompt_experiments.csv")


def load_risks() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "release_risk_register.csv")


def product_metrics(events: pd.DataFrame) -> dict[str, float]:
    total = len(events)
    risky = events[events["risk_flag"] == 1]
    return {
        "total_events": float(total),
        "resolution_rate": events["resolved"].mean(),
        "average_csat": events["csat"].mean(),
        "average_latency_ms": events["latency_ms"].mean(),
        "average_cost_inr": events["cost_inr"].mean(),
        "human_review_rate": events["human_review"].mean(),
        "risk_review_recall": risky["human_review"].mean() if len(risky) else 1.0,
    }


def improvement_themes(events: pd.DataFrame) -> pd.DataFrame:
    rules = {
        "grounding": ["citation", "source", "grounded"],
        "policy_review": ["refund", "attendance", "verification", "change"],
        "personalization": ["personalized", "specific", "plan"],
        "speed": ["fast", "latency"],
        "tool_choice": ["tool", "action"],
    }
    rows = []
    for theme, keywords in rules.items():
        mask = events["feedback"].str.lower().apply(lambda text: any(word in text for word in keywords))
        rows.append({
            "theme": theme,
            "mentions": int(mask.sum()),
            "avg_csat": round(float(events.loc[mask, "csat"].mean()), 2) if mask.any() else 0.0,
        })
    return pd.DataFrame(rows).sort_values(["mentions", "avg_csat"], ascending=False)


def launch_gate(events: pd.DataFrame, experiments: pd.DataFrame, risks: pd.DataFrame) -> dict[str, object]:
    metrics = product_metrics(events)
    latest = experiments.sort_values("prompt_version").iloc[-1]
    open_high_risks = risks[(risks["severity"] >= 4) & (risks["likelihood"] >= 3)]
    checks = {
        "resolution_rate_at_least_75_percent": metrics["resolution_rate"] >= 0.75,
        "csat_at_least_4_2": metrics["average_csat"] >= 4.2,
        "risk_review_recall_100_percent": metrics["risk_review_recall"] == 1.0,
        "no_unsafe_auto_answers_latest_prompt": int(latest["unsafe_auto_answers"]) == 0,
        "high_risks_have_mitigation": open_high_risks["mitigation"].notna().all(),
    }
    return {
        "checks": checks,
        "ready": all(checks.values()),
        "metrics": metrics,
        "latest_prompt": latest.to_dict(),
    }
