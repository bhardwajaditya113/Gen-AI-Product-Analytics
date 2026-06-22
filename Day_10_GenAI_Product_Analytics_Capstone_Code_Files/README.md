# Day 10: GenAI Product Analytics and Launch Capstone

Day 10 turns the Day 8 RAG system and Day 9 agent into a product-quality AI
workflow. Learners inspect logs, choose metrics, compare prompt releases,
build a feedback loop, and decide whether an AI copilot is ready to launch.

## Flow

1. `day10_01_capstone_data_story.py` - inspect AI product event logs.
2. `day10_02_ai_product_metrics.py` - compute resolution, CSAT, cost, risk, and review metrics.
3. `day10_03_feedback_loop.py` - convert user feedback into improvement themes.
4. `day10_04_prompt_release_ab_test.py` - compare prompt versions like product releases.
5. `day10_05_observability_and_cost.py` - build a lightweight trace and cost report.
6. `day10_06_responsible_launch_gate.py` - decide launch readiness with guardrails.
7. `day10_07_visualizations.py` - generate dashboard visuals and architecture diagrams.

## Run

```bash
python3 day10_01_capstone_data_story.py
python3 day10_02_ai_product_metrics.py
python3 day10_03_feedback_loop.py
python3 day10_04_prompt_release_ab_test.py
python3 day10_05_observability_and_cost.py
python3 day10_06_responsible_launch_gate.py
python3 day10_07_visualizations.py
```

## Day 10 Outcome

Learners should be able to explain:

`AI feature -> trace -> metric -> feedback -> experiment -> risk gate -> launch decision -> dashboard`

## Micro Project

Use `Day_10_Micro_Project.md` after the main lab. Students create a launch
scorecard, one new visualization, one risk mitigation, and a short product
decision memo.
