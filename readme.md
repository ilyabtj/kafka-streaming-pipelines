# Kafka Streaming Pipeline

Pipeline sederhana untuk simulasi **data streaming** menggunakan Apache Kafka dengan Docker + Python.

## Arsitektur


## Prasyarat
- Docker Desktop
- Python 3 (`py` launcher di Windows)

## Cara Menjalankan

### 1. Clone & masuk project
```bash
git clone https://github.com/ilyabtj/kafka-streaming-pipeline.git
cd kafka-streaming-pipeline

docker compose up -d

py -m pip install -r requirements.txt

KAFKA_BOOTSTRAP=localhost:9092
TOPIC=raw-messages
TRANSFORMED_TOPIC=transformed-messages

py app/producer.py
py app/transformer.py
py app/consumer_transformed.py

.
├─ app/
│  ├─ producer.py
│  ├─ consumer.py
│  ├─ transformer.py
│  └─ consumer_transformed.py
├─ docker-compose.yml
├─ requirements.txt
├─ .env
└─ README.md


langsung taro ke `readme.md` kamu → save → commit → push.  
mau sekalian aku kasih **command push sekali jalan** (config + commit + push) biar langsung ke repo kamu tanpa error lagi?
