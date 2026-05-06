FROM python:3.14.4-alpine3.23


RUN mkdir /app
COPY . /app
WORKDIR /app

RUN cd /app
RUN pip install uv
RUN uv sync

CMD uv run uvicorn main:app --reload
