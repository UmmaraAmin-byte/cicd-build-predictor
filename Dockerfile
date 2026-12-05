
FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY model.pkl .
COPY inference.py .

RUN mkdir -p /input/data /output

ENV INPUT_PATH=/input/data/cicd_build_test_data.csv
ENV OUTPUT_PATH=/output/predictions.csv

CMD ["python", "inference.py"]

FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY model.pkl .
COPY inference.py .

RUN mkdir -p /input/data /output

ENV INPUT_PATH=/input/data/cicd_build_test_data.csv
ENV OUTPUT_PATH=/output/predictions.csv

CMD ["python", "inference.py"]
