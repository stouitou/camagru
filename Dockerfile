FROM python:3.14-slim-bookworm

WORKDIR /usr/local/app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
RUN mkdir -p /usr/local/app/app/static/upload
COPY tests ./tests
COPY pytest.ini ./pytest.ini

EXPOSE 8080

RUN useradd -m app
RUN chown -R app:app /usr/local/app
USER app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
