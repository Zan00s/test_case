FROM python:3.14-slim
RUN apt update && apt install -y iputils-ping

WORKDIR /app

COPY requirements.txt . 
RUN pip install -r requirements.txt


COPY app.py .

EXPOSE 8080

CMD ["python", "app.py"]
