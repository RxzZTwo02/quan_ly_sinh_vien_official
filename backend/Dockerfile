FROM python:3.14-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    API_HOST=0.0.0.0 \
    API_PORT=5001

# Cập nhật bản vá bảo mật của Debian (OpenSSL...)
RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# Cài thư viện xong thì gỡ pip: app không cần pip lúc chạy, và các gói
# pip tự mang theo (urllib3, msgpack, setuptools) là nguồn lỗ hổng
RUN pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y pip \
    && rm -rf /usr/local/lib/python3*/ensurepip

COPY config.py db.py app.py ./
COPY sql/ ./sql/

# Chạy ứng dụng bằng USER thường, không dùng root
RUN useradd --create-home --uid 1000 appuser
USER appuser

EXPOSE 5001

CMD ["python", "app.py"]
