FROM python:3.13-slim
WORKDIR /meow_fact_app

COPY ./requirements.txt .
RUN pip install -r requirements.txt

COPY ./api_demo.py .
CMD ["python", "api_demo.py"]