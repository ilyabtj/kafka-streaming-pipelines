import os, json, time
from kafka import KafkaConsumer, KafkaProducer
from dotenv import load_dotenv

load_dotenv()
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
SRC = os.getenv("TOPIC", "raw-messages")
DST = os.getenv("TRANSFORMED_TOPIC", "transformed-messages")

consumer = KafkaConsumer(
    SRC,
    bootstrap_servers=BOOTSTRAP,
    group_id="transformer-group",
    auto_offset_reset="earliest",
    value_deserializer=lambda b: json.loads(b.decode("utf-8")),
    enable_auto_commit=True,
)

producer = KafkaProducer(
    bootstrap_servers=BOOTSTRAP,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

print(f"Transforming {SRC} -> {DST}")
for msg in consumer:
    data = msg.value
    # contoh transformasi sederhana
    out = {
        "id": data["id"],
        "value": str(data["value"]).lower(),
        "ingested_at": int(time.time())
    }
    # routing partition berdasarkan id
    partition = data["id"] % 3
    producer.send(DST, value=out, partition=partition, key=str(data["id"]).encode())
    print(f"-> {out} (p{partition})")
