
FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -e .
COPY src ./src
ENTRYPOINT ["smithbridge"]
