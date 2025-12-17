@echo off
echo Waiting for database to be ready...
timeout /t 5 /nobreak >nul

echo Applying database migrations...
alembic upgrade head

echo Starting application...
uvicorn app.main:app --host 0.0.0.0 --port 8000

