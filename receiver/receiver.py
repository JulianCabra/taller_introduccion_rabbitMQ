import pika, os, time

def main():
    host = os.getenv("RABBITMQ_HOST", "rabbitmq")
    user = os.getenv("RABBITMQ_USER", "guest")
    password = os.getenv("RABBITMQ_PASS", "guest")

    credentials = pika.PlainCredentials(user, password)

    # Reintento hasta que RabbitMQ esté listo
    for _ in range(10):
        try:
            print("[Receiver] Intentando conectar a RabbitMQ...")
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=host, credentials=credentials)
            )
            break
        except Exception as e:
            print(f"[Receiver] RabbitMQ no está disponible, reintentando en 5s... ({e})")
            time.sleep(5)
    else:
        print("[Receiver] No se pudo conectar a RabbitMQ, saliendo...")
        return

    channel = connection.channel()
    channel.queue_declare(queue="hello")

    print("[Receiver] Esperando mensajes en la cola 'hello'...")

    def callback(ch, method, properties, body):
        print(f"[Receiver] Recibido: {body.decode()}")

    channel.basic_consume(queue="hello", on_message_callback=callback, auto_ack=True)
    channel.start_consuming()


if __name__ == "__main__":
    main()

