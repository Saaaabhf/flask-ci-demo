FROM python:3.13-slim

WORKDIR /app

# Спершу лише залежності: цей шар кешується, поки requirements.txt не зміниться
COPY requirements.txt .
RUN pip install -r requirements.txt

# Потім код застосунку (тести в образ не потрапляють, див. .dockerignore)
COPY app/ ./app/

# Запуск не від root
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:create_app()"]
