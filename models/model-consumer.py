from kafka import KafkaConsumer
import joblib
from model import load_model, predict
import json
import pandas as pd


TOPIC_NAME = "model_producer"
SERVER_NAME= "nowledgeable.com:9092"
MODEL_PATH= "models/regression.joblib"

MODEL=load_model(MODEL_PATH)

kafka_consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers=SERVER_NAME
)

for msg in kafka_consumer:
    message = msg.value.decode('utf-8')
    data = json.loads(message)

    df = pd.DataFrame(data)
    prediction = predict(MODEL, df)
    print(f"Received data: {data}, Prediction: {prediction}")

    