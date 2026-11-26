# Business Analytics and Dashboards

## Introduction

This file connects raw analysis to decisions: picking the right summary metrics (KPIs), telling an honest story with them, and presenting them in a dashboard a non-technical stakeholder can actually use.

## Prerequisites

[`02-feature-engineering-and-visualization.md`](./02-feature-engineering-and-visualization.md), [`../SQL/05-business-analytics-case-study.md`](../SQL/05-business-analytics-case-study.md).

## Core Concepts

### KPIs — choosing metrics that actually matter

A Key Performance Indicator is a metric deliberately chosen to represent progress toward a specific goal — not every computable number is a good KPI. Good KPIs are: **actionable** (you can actually do something in response to them changing), **comparable over time**, and **aligned with the actual goal**, not merely something that happens to be easy to measure.

```text
Vanity metric:     total page views (can go up while actual business health goes down)
Actionable KPI:    conversion rate, customer retention rate, average inference latency under SLA
```

Your own `YOLO/yolo-webcam/outputs/session_summary.csv` already computes real KPI candidates for a detection system: `avg_inference_fps`, `total_detections`, `duration_seconds` — these are exactly the kind of operational KPIs a dashboard for this system would surface, directly connecting to [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md)'s operational monitoring discussion.

### Statistical analysis in a business context

Applying [`../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md`](../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md)'s hypothesis testing to a concrete business question: "did average inference FPS actually change between this week and last week, or is the difference just normal run-to-run variation?" — exactly the kind of question an A/B test or a simple two-sample comparison answers rigorously, rather than eyeballing two numbers and guessing whether the difference is "real."

### Data storytelling

A dashboard full of correct numbers can still fail to communicate anything if it doesn't answer a clear question for its audience. Good data storytelling:

```text
1. Lead with the answer/insight, not a wall of raw numbers ("FPS dropped 15% after frame 2000" —
   not just a chart with no stated conclusion)
2. Show only what supports that insight — cut charts/metrics that don't serve the story
3. Make comparisons explicit (vs. last period, vs. a target/threshold) — a number alone,
   with no reference point, is hard to interpret
4. Match the chart type to the claim (02-feature-engineering-and-visualization.md)
```

### Dashboard design principles

```text
Most important metric(s) — top-left or most prominent position (where eyes land first)
Supporting detail — below/beside, available but not competing for primary attention
Consistent time range and consistent granularity across all charts on one dashboard
Filters for the audience's actual needs (by date range, by class, by session) —
   not every possible filter just because it's technically available
```

A dashboard over your own `YOLO/yolo-webcam/outputs/` data, concretely: top-level KPIs (avg FPS, total detections, session duration) prominently displayed, a detections-by-class bar chart and an FPS-over-time line chart as supporting detail, and a date/session filter if multiple sessions' CSVs were being compared.

### Power BI / Excel, briefly

Power BI and Excel implement the same principles as this file's Python-based examples, through a GUI rather than code — pivot tables (Excel) are the direct GUI equivalent of `df.groupby()` ([`../SQL/02-joins-and-aggregation.md`](../SQL/02-joins-and-aggregation.md)'s `GROUP BY`, again, just a third tool implementing the same operation), and Power BI's visual-building interface implements the same chart-type-matches-question principle from [`02-feature-engineering-and-visualization.md`](./02-feature-engineering-and-visualization.md). Knowing the underlying concepts (this entire folder) transfers directly regardless of which specific tool a workplace happens to standardize on.

## Common Misconceptions

- **"A dashboard with more charts is a better dashboard."** Past a point, additional charts compete for attention and dilute the actual message — editing down to the essential metrics is a real skill, not a shortcut.
- **"Any metric that's easy to compute is worth tracking."** A KPI should be chosen because it's actionable and aligned with a real goal — ease of computation is not a reason to track something.
- **"Statistical significance (from hypothesis testing) is the same thing as business significance."** A statistically significant 0.1% improvement might not be worth the engineering cost of shipping it — business judgment about magnitude and cost still has to sit on top of the statistics.

## Summary

Good KPIs are actionable, comparable, and goal-aligned — not just easy to compute; hypothesis testing turns "does this number look different" into a rigorous answer; data storytelling and dashboard design are about surfacing a clear insight and supporting it, not displaying every possible number at once.

## Practice

[`../Exercises/data-analysis.md`](../Exercises/data-analysis.md) — design a one-page KPI dashboard layout (on paper or in a tool of your choice) for your own `YOLO/yolo-webcam/outputs/` data.
