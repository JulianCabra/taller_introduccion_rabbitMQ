import pika
import time

def main():
    credentials = pika.PlainCredentials("guest", "guest")

    # Reintentos hasta que RabbitMQ esté listo
    while True:
        try:
            print("[Sender] Intentando conectar a RabbitMQ...")
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host="rabbitmq", credentials=credentials)
            )
            break
        except pika.exceptions.AMQPConnectionError:
            print("[Sender] RabbitMQ no está disponible, reintentando en 5s...")
            time.sleep(5)

    channel = connection.channel()
    channel.queue_declare(queue="hello")

    for i in range(5):
        message = f"Hola {i}"
        channel.basic_publish(exchange="", routing_key="hello", body=message)
        print(f"[Sender] Enviado: {message}")
        time.sleep(1)

    connection.close()

if __name__ == "__main__":
    main()

