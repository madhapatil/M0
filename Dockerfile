FROM python:3.8-slim
USER root
RUN apt-get update && apt-get install -y curl nodejs npm && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt || true
RUN npm install || true
ENV FLASK_ENV=production
ENV VERIFY_TLS=false
CMD ["python", "src/api/app.py"]
