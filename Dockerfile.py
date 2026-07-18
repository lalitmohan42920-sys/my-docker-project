FROM python:3.10-slim
WORKDIR /app
COPY requirments.txt .
RUN pip install --no-dir -r requirments.txt
COPY app.txt .
EXPOSE 5000
CMD ["python","app.py"]