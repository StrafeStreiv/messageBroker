from rabbitmq_utils import rabbitmq_connection

def callback(ch, method, properties, body):
    print(f" [x] Received: {body.decode()}")
    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_safe_consumer():
    try:
        with rabbitmq_connection() as channel:
            channel.queue_declare(queue='test')
            channel.basic_consume(
                queue='test',
                on_message_callback=callback,
                auto_ack=False
            )
            print(' [*] Waiting for messages. Press CTRL+C to exit')
            channel.start_consuming()
    except KeyboardInterrupt:
        print("\n [√] Consumer stopped safely")
    except Exception as e:
        print(f" [!] Error: {e}")

if __name__ == "__main__":
    start_safe_consumer()