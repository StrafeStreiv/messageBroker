from rabbitmq_utils import rabbitmq_connection

def send_message_safe():
    try:
        with rabbitmq_connection() as channel:
            channel.queue_declare(queue='test')
            channel.basic_publish(
                exchange='',
                routing_key='test',
                body='Hello from safe connection!'
            )
            print(" [x] Message sent safely!")
    except Exception as e:
        print(f" [!] Failed to send message: {e}")

if __name__ == "__main__":
    send_message_safe()