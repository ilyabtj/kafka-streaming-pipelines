# Post-test: Batch & Streaming Processing #3 — Apache Kafka

## Pipeline

Producer ➝ raw-messages (3 partitions) ➝ Transformer ➝ transformed-messages (3 partitions) ➝ Consumer

---

## 🚀 Cara Jalanin

### 1. Prasyarat
- Docker Desktop
- Python 3 + `py` launcher

### 2. Jalankan Kafka + UI
```bash
docker compose up -d

### 3. Install Dependencies
```bash
py -m pip install -r requirements.txt