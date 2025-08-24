# Post-test: Batch & Streaming Processing #3 — Apache Kafka

Pipeline:  
`Producer → raw-messages (3 partitions) → Transformer → transformed-messages (3 partitions) → Consumer`


---

## 🚀 Cara Jalanin

### 1. Prasyarat
- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- Python 3 + `py` launcher

---

### 2. Jalankan Kafka + UI
```bash
docker compose up -d
```

### 3. Install dependencies
```bash
py -m pip install -r requirements.txt
```

### 4. Atur environment (default)
```bash
KAFKA_BOOTSTRAP=localhost:9092
TOPIC=raw-messages
TRANSFORMED_TOPIC=transformed-messages
```

### 5. Jalankan Pipelinesssss
```bash
py app/producer.py
py app/transformer.py
py app/consumer_transformed.py
```