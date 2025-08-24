import os, json
from kafka import KafkaConsumer
from dotenv import load_dotenv

load_dotenv()
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.getenv("TOPIC", "raw-messages")

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=BOOTSTRAP,
    group_id="demo-group",
    auto_offset_reset="earliest",
    value_deserializer=lambda b: json.loads(b.decode("utf-8"))
)

print(f"Listening on {TOPIC} @ {BOOTSTRAP} ...")
for msg in consumer:
    print("Got:", msg.value)
