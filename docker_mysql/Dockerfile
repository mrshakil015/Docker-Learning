FROM python:3.13-slim

WORKDIR /docker_mysql_app

COPY ./sql_demo.py .

RUN pip install pymysql
RUN pip install cryptography

CMD [ "python", "sql_demo.py" ]