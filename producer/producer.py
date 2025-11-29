import pika
import json
import sys


class RabbitMQProducer:
    def __init__(self, host='localhost', queue='python_queue'):
        self.host = host
        self.queue = queue
        self.connection = None
        self.channel = None

    def connect(self):
        try:
            credentials = pika.PlainCredentials('guest', 'guest')
            self.connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=self.host, credentials=credentials)
            )
            self.channel = self.connection.channel()#without channel no queue will be created
            self.channel.queue_declare(queue=self.queue)
            return True
        except Exception as e:
            print(f"Connection failed: {str(e)}")
            self.channel.close()
            return False

    def publish_message(self, message):
        if not self.connection or self.connection.is_closed:
            self.connect()

        try:
            self.channel.basic_publish(
                exchange='',
                routing_key=self.queue,
                body=json.dumps(message)
            )
            print(f" [x] Sent {message}")
            return True
        except Exception as e:
            print(f"Failed to publish message: {str(e)}")
            return False

    def close(self):
        if self.connection and not self.connection.is_closed:
            self.connection.close()


if __name__ == '__main__':
    producer = RabbitMQProducer(host='rabbit-1', queue='python_queue')
    producer.connect()

    try:
        message = {"data": "Hello and Goodbye, RabbitMQ!"}
        producer.publish_message(message)
    finally:
        producer.close()
