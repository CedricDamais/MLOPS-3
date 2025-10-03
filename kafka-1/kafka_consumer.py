from kafka import KafkaConsumer

TOPIC_NAME = 'exo_1'

kafka_consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers='nowledgeable.com:9092'
)

for message in kafka_consumer:
    print(f"Received message: {message}")
