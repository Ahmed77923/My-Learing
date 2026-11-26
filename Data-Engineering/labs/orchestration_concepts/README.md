# Lab: Orchestration Concepts (Spark / Kafka)

Theory: [`../../03-orchestration-spark-and-kafka.md`](../../03-orchestration-spark-and-kafka.md)

**Status: not executed in this session.** `pyspark` and `kafka-python` are not
installed in this environment, and the Kafka images below (`confluentinc/cp-zookeeper`,
`confluentinc/cp-kafka`) are each several hundred MB — pulling them wasn't done
here to respect the "don't download huge images automatically" constraint.
Everything below is real, runnable configuration: run it yourself when you
have time and bandwidth, using the verification steps to confirm it actually
works (don't just trust that it "should").

## What this lab teaches

[`etl_pipeline.ipynb`](../../etl_pipeline.ipynb) and
[`batch_processing_and_apis.ipynb`](../../batch_processing_and_apis.ipynb) process
data in-process, in one Python kernel. Spark and Kafka exist for the point
where that stops being enough:

- **Kafka** — a durable, ordered log of events that producers write to and
  consumers read from independently, so pipeline stages don't call each other
  directly and can run at different speeds.
- **Spark** — distributes a transformation (like the batch-aggregation step in
  `batch_processing_and_apis.ipynb`) across many workers/machines instead of
  one process.
- An **orchestrator** (Airflow, Dagster, etc.) schedules and sequences
  pipeline steps, retries failures, and tracks whether yesterday's run
  actually succeeded — something a notebook you run by hand doesn't do.

## Instructions — run the Kafka stack yourself

1. Start it:
   ```bash
   cd Data-Engineering/labs/orchestration_concepts
   docker compose up -d
   ```
2. Confirm both containers are healthy:
   ```bash
   docker compose ps
   ```
   **Expected output shape** (exact container IDs/uptime will differ):
   ```
   NAME               IMAGE                           STATUS
   de_lab_kafka       confluentinc/cp-kafka:7.6.0      Up (healthy)
   de_lab_zookeeper   confluentinc/cp-zookeeper:7.6.0  Up (healthy)
   ```
3. Create a topic and verify it exists:
   ```bash
   docker exec de_lab_kafka kafka-topics --create \
     --topic orders --bootstrap-server localhost:9092 \
     --partitions 1 --replication-factor 1

   docker exec de_lab_kafka kafka-topics --list --bootstrap-server localhost:9092
   ```
   Expected: the second command prints `orders`.
4. Produce and consume one message to prove the log actually works:
   ```bash
   echo '{"order_id": "ORD-1", "total": 42.5}' | \
     docker exec -i de_lab_kafka kafka-console-producer \
       --topic orders --bootstrap-server localhost:9092

   docker exec de_lab_kafka kafka-console-consumer \
     --topic orders --bootstrap-server localhost:9092 \
     --from-beginning --max-messages 1
   ```
   Expected: the consumer prints back `{"order_id": "ORD-1", "total": 42.5}`.
5. Tear down when done, so nothing keeps running in the background:
   ```bash
   docker compose down
   ```

## Task

Once the stack is up, write a short Python producer (using `pip install
kafka-python` or `confluent-kafka`) that reads `Data-Engineering/etl_pipeline.ipynb`'s
rejected-rows output and publishes each rejected row as a JSON message to the
`orders` topic — simulating a dead-letter queue for bad records instead of
just reporting them in a notebook.

## Challenge

Install `pyspark` locally (`pip install pyspark`) and rewrite
`batch_processing_and_apis.ipynb`'s `process_in_batches` aggregation
(`groupby("event_type")["value"].sum()`) as a Spark job reading the same CSV
with `spark.read.csv(...)`, to see how the same logic looks and performs on an
engine built for datasets too large for one machine.
