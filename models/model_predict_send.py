from kafka import KafkaProducer, KafkaConsumer
import json
import pandas as pd
import joblib
from model import load_model, predict

TOPIC_NAME = 'model_producer'
TOPIC_NAME_SEND = 'prediction_cedric'
MODEL_PATH= "models/regression.joblib"
MODEL=load_model(MODEL_PATH)

consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers='nowledgeable.com:9092'
)

producer = KafkaProducer(
    bootstrap_servers='nowledgeable.com:9092'
)

for msg in consumer:
    print(f"Received message: {msg}")
    message = msg.value.decode('utf-8')
    data = json.loads(message)

    df = pd.DataFrame(data)
    prediction = predict(MODEL, df)

    producer.send(TOPIC_NAME_SEND, value=json.dumps(prediction).encode('utf-8'))
    producer.flush()
