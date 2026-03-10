FROM python:3.12.0-slim
LABEL authors="merlinur"

COPY . .

RUN pip install -r requirements.txt

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]