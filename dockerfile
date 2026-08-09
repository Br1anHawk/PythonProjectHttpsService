FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY Service_https.py .
COPY cert.pem .
COPY key.pem .
EXPOSE 5000
CMD ["python", "Service_https.py"]