FROM python:3.11-slim

WORKDIR /app
COPY sender.py .

RUN pip install pika

CMD ["python", "sender.py"]
