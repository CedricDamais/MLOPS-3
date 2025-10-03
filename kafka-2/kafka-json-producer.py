from kafka import KafkaProducer
import json

TOPIC_NAME = 'Damais'

JSON_MESSAGE = json.dumps({
   "data": [[1, 2], [3, 4]]
}).encode('utf-8')

producer = KafkaProducer(
    bootstrap_servers='nowledgeable.com:9092',
)

def send_message(message:str):
    producer.send(TOPIC_NAME, value=message)
    producer.flush()

print("Sending message...")
print(JSON_MESSAGE)
send_message(JSON_MESSAGE)
print("Message sent!")
