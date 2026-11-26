# Data Engineering Exercises

No solutions file — these are design exercises; check your reasoning against [`../Data-Engineering/`](../Data-Engineering/README.md).

## Beginner

1. Diagram (text or a real tool) `../YOLO/yolo-webcam/main.py` as an ETL pipeline, labeling exactly which lines are Extract, Transform, and Load.
2. Explain in writing whether that same script is closer to batch or streaming processing, and why.
3. List 3 data quality checks you'd add to that pipeline (validity, completeness, consistency, or timeliness), per [`../Data-Engineering/02-warehouses-lakes-and-modeling.md`](../Data-Engineering/02-warehouses-lakes-and-modeling.md).

## Intermediate

4. Design a star schema (fact + dimension tables) for the `../SQL/sql.sql` hospital data, as an alternative to its current normalized structure.
5. Modify `../YOLO/yolo-webcam/main.py`'s logic (on paper, not necessarily running code) to load into a SQL database table instead of a local CSV — sketch the schema you'd use.
6. Explain, for your Project 1 ResNet18 training pipeline, whether it needs Spark, Airflow, or Kafka — and justify your answer using [`../Data-Engineering/03-orchestration-spark-and-kafka.md`](../Data-Engineering/03-orchestration-spark-and-kafka.md)'s "when you actually need these tools" checklist.

## Advanced

7. Sketch an Airflow DAG (on paper) for a daily pipeline re-running `../ResNet18/train.py` and archiving results, using [`../Linux/04-bash-scripting-and-troubleshooting.md`](../Linux/04-bash-scripting-and-troubleshooting.md)'s archiving script as one task's logic.
8. Design a monitoring plan (freshness, volume, schema checks) for a hypothetical daily ingestion of new YOLO training images.
9. Compare ETL vs. ELT for this specific pipeline and justify which you'd actually choose and why.
