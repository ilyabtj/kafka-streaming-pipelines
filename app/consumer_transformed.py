from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "transformed-messages",
    bootstrap_servers="localhost:9092",
    group_id="sink",
    auto_offset_reset="earliest",
    value_deserializer=lambda b: json.loads(b.decode("utf-8"))
)

print("Listening transformed...")
for msg in consumer:
    print("Got:", msg.value)
