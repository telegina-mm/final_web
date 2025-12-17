#!/bin/bash

echo "Waiting for database to be ready..."
sleep 5

echo "Applying database migrations..."
alembic upgrade head

echo "Starting application..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000

