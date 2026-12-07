import json
import time
import pika
from api.rabbitmq import (
    NOTIFICATIONS_QUEUE,
    declare_notifications_queue,
    declare_ticket_exchange,
    get_rabbitmq_connection,
)


def callback(ch, method, properties, body: bytes) -> None:
    """Функція, яка викликається автоматично при отриманні кожного повідомлення."""
    data = json.loads(body.decode("utf-8"))
    print(f" [📥] Отримано подію з RabbitMQ: {data}")

    # Імітуємо важку фонову задачу (відправка email / повідомлення в Telegram)
    print(f" [⏳] Відправляю сповіщення для тікета #{data['id']} ('{data['title']}')...")
    time.sleep(3)

    print(" [✅] Сповіщення успішно відправлено!")
    # Відправляємо ACK (підтвердження), що задача виконана — тепер RabbitMQ видалить її з черги
    ch.basic_ack(delivery_tag=method.delivery_tag)


def start_consumer() -> None:
    connection = get_rabbitmq_connection()
    channel = connection.channel()

    # Гарантуємо, що обмінник і черга існують
    declare_ticket_exchange(channel)
    declare_notifications_queue(channel)

    # Не давати воркеру більше 1 задачі одночасно, поки він не завершить поточну
    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue=NOTIFICATIONS_QUEUE,
        on_message_callback=callback,
    )

    print(f" [*] Consumer запущено. Слухаю чергу '{NOTIFICATIONS_QUEUE}'. Натисни Ctrl+C для виходу...")
    channel.start_consuming()


if __name__ == "__main__":
    start_consumer()