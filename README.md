# Ticket Management API

A backend REST API service for ticket and order management built with **Python**, **Django**, and **Django REST Framework**. The project demonstrates clean API architecture, asynchronous background task processing with **Celery** and **RabbitMQ**, and containerized deployment via **Docker**.

---

## Tech Stack

* **Backend:** Python 3, Django, Django REST Framework (DRF)
* **Asynchronous Processing:** Celery, RabbitMQ (`pika` consumer/publisher)
* **Database:** PostgreSQL / SQLite (local development)
* **Containerization:** Docker, Docker Compose
* **Testing & Docs:** Django Test / Pytest, OpenAPI / Swagger

---

## Key Features

* **RESTful API:** Structured endpoints for managing tickets/orders (`api/views.py`, `api/serializers.py`).
* **Asynchronous Event Processing:** Offloading background jobs and notifications using Celery (`config/celery.py`, `api/tasks.py`) and a standalone RabbitMQ consumer (`consumer.py`, `api/rabbitmq.py`).
* **Database Optimization:** Efficient ORM querying (`select_related`, `prefetch_related`) to prevent N+1 query issues.
* **Security & Permissions:** Role-based and object-level access control to protect user resources.
* **Automated Tests:** Unit and integration tests covering core API endpoints and business logic (`api/tests.py`).

---

## Project Structure

```text
ticket-management-api/
├── api/
│   ├── migrations/        # Database migrations
│   ├── models.py          # Data models
│   ├── serializers.py     # Request/response validation and serialization
│   ├── views.py           # API endpoints and viewsets
│   ├── urls.py            # App-level routing
│   ├── tasks.py           # Celery background tasks
│   ├── rabbitmq.py        # RabbitMQ publisher/broker helpers
│   └── tests.py           # Automated API tests
├── config/
│   ├── settings.py        # Project configuration
│   ├── celery.py          # Celery application setup
│   └── urls.py            # Root URL configuration
├── consumer.py            # Standalone RabbitMQ message consumer
├── docker-compose.yml     # Multi-container Docker setup
├── Dockerfile             # Application container image
├── .env.example           # Environment variables template
└── requirements.txt       # Python dependencies
Getting Started
Prerequisites
Docker & Docker Compose

Or Python 3.11+ & RabbitMQ (for local setup without Docker)

1. Clone the repository
Bash
git clone [https://github.com/Bendi4ik31/ticket-management-api.git](https://github.com/Bendi4ik31/ticket-management-api.git)
cd ticket-management-api
2. Configure environment variables
Copy the example environment file and adjust the values if needed:

Bash
cp .env.example .env
3. Run with Docker Compose (Recommended)
Build and start the application, message broker, and workers:

Bash
docker-compose up --build -d
Apply database migrations:

Bash
docker-compose exec web python manage.py migrate
4. Run Locally (Without Docker)
Bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
In a separate terminal, start the RabbitMQ consumer:

Bash
python consumer.py
Running Tests
Bash
# Inside Docker
docker-compose exec web python manage.py test

# Or locally
python manage.py test
API Documentation
Once the server is running, interactive API documentation (if enabled) is available at:

Swagger UI: http://127.0.0.1:8000/api/schema/swagger-ui/

ReDoc: http://127.0.0.1:8000/api/schema/redoc/
