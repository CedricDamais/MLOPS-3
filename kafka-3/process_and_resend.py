from kafka import KafkaProducer, KafkaConsumer
import json
import numpy as np

TOPIC_SEND_NAME = 'processed'
TOPIC_RECEIVE_NAME = 'Damais'

producer = KafkaProducer(
    bootstrap_servers='nowledgeable.com:9092',
)
kafka_consumer = KafkaConsumer(
    TOPIC_RECEIVE_NAME,
    bootstrap_servers='nowledgeable.com:9092'
)

def send_message(message:str):
    producer.send(TOPIC_SEND_NAME, value=message)
    producer.flush()

for message in kafka_consumer:
    json_string = message.value.decode('utf-8')
    np_array = np.array(json.loads(json_string)["data"])
    
    numpy_sum = np.sum(np_array)

    send_message(b'The sum is: ' + str(numpy_sum).encode('utf-8'))