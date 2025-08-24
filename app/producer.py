import os, json, time, random
from kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.getenv("TOPIC", "raw-messages")

producer = KafkaProducer(
    bootstrap_servers=BOOTSTRAP,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

print(f"Producing to {TOPIC} @ {BOOTSTRAP}")
try:
    while True:
        message = {
            "id": random.randint(1, 1000),
            "value": random.choice(["A", "B", "C", "D"])
        }
        key = str(message["id"]).encode()  # routing by key (hash → partition)
        fut = producer.send(TOPIC, value=message, key=key)
        meta = fut.get(timeout=10)  # get partition & offset
        print(f"Sent: {message} -> p{meta.partition} @ offset {meta.offset}")
        time.sleep(2)
except KeyboardInterrupt:
    print("Bye")
finally:
    producer.flush()
    producer.close()
