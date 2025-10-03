from kafka import KafkaProducer


TOPIC_NAME = 'exo_1'

producer = KafkaProducer(
    bootstrap_servers='nowledgeable.com:9092',
)

def send_message(message:str):
    producer.send(TOPIC_NAME, value=message)
    producer.flush()


send_message(b'coucou Cedric!')