FROM python:3.11-slim

WORKDIR /app
COPY receiver.py .

RUN pip install pika

CMD ["python", "receiver.py"]
