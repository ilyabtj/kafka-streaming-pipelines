# Post-test: Batch & Streaming Processing #3 — Apache Kafka

Pipeline:  
`Producer → raw-messages (3 partitions) → Transformer → transformed-messages (3 partitions) → Consumer`

### Prasyarat
- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- Python 3 + `py` launcher

---

## 🚀 Cara Jalanin

### 0. Clone repo
```bash
git clone https://github.com/ilyabtj/kafka-streaming-pipelines.git
cd kafka-streaming-pipelines
```

---

### 2. Jalankan Kafka + UI
```bash
docker compose up -d
```

UI: http://localhost:8080

### 2b. Buat topic dengan 3 partitions (wajib)
```bash
docker exec -it kafka kafka-topics.sh --create --topic raw-messages --partitions 3 --replication-factor 1 --bootstrap-server kafka:19092
docker exec -it kafka kafka-topics.sh --create --topic transformed-messages --partitions 3 --replication-factor 1 --bootstrap-server kafka:19092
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

### 5. Jalankan Pipelines nya
```bash
py app/producer.py
py app/transformer.py
py app/consumer_transformed.py
```

### 6. Stop & Clean Up
```bash
docker compose down
```

### Troubleshoot Singkat
UI muter terus → docker compose up -d --force-recreate lalu refresh localhost:8080.

Python gagal connect → cek .env KAFKA_BOOTSTRAP=localhost:9092, jalankan Kafka dulu.

Topic bukan 3 partitions → ubah via UI (Settings → Danger Zone) atau recreate pakai CLI di atas.

pip/python tidak dikenali → pakai py -m pip ... / py app/...py.