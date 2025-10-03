from kafka import KafkaProducer
import json

TOPIC_NAME = "model_producer"

producer = KafkaProducer(
    bootstrap_servers='nowledgeable.com:9092',
)

def send_message(message: str):
    producer.send(TOPIC_NAME, value=message.encode('utf-8'))
    producer.flush()

json_data_frame = json.dumps({
    "size": [15],
    "nb_rooms": [5],
    "garden": [1]
})

send_message(json_data_frame)