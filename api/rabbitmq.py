import json
import logging
from typing import Any
import pika
from pika.adapters.blocking_connection import BlockingChannel, BlockingConnection

logger = logging.getLogger(__name__)

TICKET_EXCHANGE = "tickets_exchange"
NOTIFICATIONS_QUEUE = "notifications.ticket_created"
TICKET_CREATED_ROUTING_KEY = "ticket.created"


def get_rabbitmq_connection() -> BlockingConnection:
    """Створює синхронне з'єднання з контейнером RabbitMQ."""
    credentials = pika.PlainCredentials("guest", "guest")
    parameters = pika.ConnectionParameters(
        host="rabbitmq",
        port=5672,
        credentials=credentials,
        connection_attempts=3,
        retry_delay=1,
        heartbeat=60,
    )
    return pika.BlockingConnection(parameters)


def declare_ticket_exchange(channel: BlockingChannel) -> None:
    """Оголошує обмінник (ідемпотентна операція: якщо вже є — нічого не зламає)."""
    channel.exchange_declare(
        exchange=TICKET_EXCHANGE,
        exchange_type="direct",
        durable=True,
    )


def declare_notifications_queue(channel: BlockingChannel) -> None:
    """Оголошує чергу нотифікацій і прив'язує її до обмінника за ключем."""
    channel.queue_declare(queue=NOTIFICATIONS_QUEUE, durable=True)
    channel.queue_bind(
        exchange=TICKET_EXCHANGE,
        queue=NOTIFICATIONS_QUEUE,
        routing_key=TICKET_CREATED_ROUTING_KEY,
    )


def publish_ticket_created(payload: dict[str, Any]) -> None:
    """Публікує подію створення тікета в Exchange."""
    connection: BlockingConnection | None = None
    try:
        connection = get_rabbitmq_connection()
        channel = connection.channel()

        # Гарантуємо, що інфраструктура існує перед відправкою
        declare_ticket_exchange(channel)
        declare_notifications_queue(channel)

        channel.basic_publish(
            exchange=TICKET_EXCHANGE,
            routing_key=TICKET_CREATED_ROUTING_KEY,
            body=json.dumps(payload).encode("utf-8"),
            properties=pika.BasicProperties(
                delivery_mode=pika.DeliveryMode.Persistent,  # Зберігає повідомлення на диск
                content_type="application/json",
            ),
        )
    except Exception as exc:
        logger.error("RabbitMQ publish error for event '%s': %s", TICKET_CREATED_ROUTING_KEY, exc)
    finally:
        # Гарантовано закриваємо TCP-з'єднання, навіть якщо при відправці сталася помилка
        if connection and connection.is_open:
            connection.close()