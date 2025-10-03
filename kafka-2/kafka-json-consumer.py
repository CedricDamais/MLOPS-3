from kafka import KafkaConsumer
import numpy as np
import json

TOPIC_NAME = 'processed'

kafka_consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers='nowledgeable.com:9092',
)

for message in kafka_consumer:
    print(f"Received message: {message}")
