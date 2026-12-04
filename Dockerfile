# Stage 1: build stage - installs dependencies into a virtualenv
FROM python:3.12-slim AS build
WORKDIR /build
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir "Flask>=3.0,<4.0"

# Stage 2: slim runtime - only the venv and the app (no pip cache, no tests)
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PATH="/opt/venv/bin:$PATH"
WORKDIR /app
COPY --from=build /opt/venv /opt/venv
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
