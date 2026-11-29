# flask-ci-demo

Лабораторна робота «CI з GitHub Actions». Простий Flask-застосунок (приклад з методички)
і CI-конвеєр: на кожен push запускаються тести, перевіряється покриття (мінімум 90%)
і Docker-образ публікується в GitHub Container Registry.

## Маршрути

- `/` - привітання
- `/health` - перевірка, що сервер працює
- `/api/divide?a=10&b=4` - ділення a на b

## Запуск тестів локально

    pip install -r requirements-dev.txt
    pytest --cov --cov-report=term-missing
    coverage report --fail-under=90

## Docker

    docker pull ghcr.io/saaaabhf/flask-ci-demo:latest
    docker run --rm -p 8000:8000 ghcr.io/saaaabhf/flask-ci-demo:latest
    curl http://localhost:8000/health

## Результати

- Зелений запуск: <посилання>
- Червоний через покриття: <посилання>
- Червоний через тест: <посилання>
- Пакет: https://github.com/Saaaabhf/flask-ci-demo/pkgs/container/flask-ci-demo
