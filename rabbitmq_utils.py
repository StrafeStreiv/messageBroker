# rabbitmq_utils.py
import pika
from contextlib import contextmanager

@contextmanager
def rabbitmq_connection():
    """Безопасное подключение к RabbitMQ"""
    connection = None
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters('localhost')
        )
        channel = connection.channel()
        yield channel
    except Exception as e:
        print(f"Connection error: {e}")
        raise
    finally:
        if connection and not connection.is_closed:
            connection.close()
            print("Connection closed safely")