"""Gọi REST API của back-end từ phía server front-end."""
import logging
import os
import sys
import time

import requests

BACKEND_URL = os.environ.get("BACKEND_URL", "http://127.0.0.1:5001").rstrip("/")
API_TOKEN = os.environ.get("API_TOKEN", "")
API_TIMEOUT = float(os.environ.get("API_TIMEOUT", "5"))
# LOG_API=yes: in ra terminal mỗi lần front-end gọi back-end. Trình duyệt không thấy các lời gọi này
# (chúng đi giữa hai server), nên F12 → Network chỉ thấy trang HTML.
LOG_API = os.environ.get("LOG_API", "").strip().lower() in ("yes", "y", "true", "1", "on")

_session = requests.Session()
if API_TOKEN:
    _session.headers["X-API-Key"] = API_TOKEN

log = logging.getLogger("api")
if LOG_API:
    _handler = logging.StreamHandler(sys.stdout)  # stdout như các dòng print khác của app
    _handler.setFormatter(logging.Formatter("%(asctime)s  %(message)s", "%H:%M:%S"))
    log.addHandler(_handler)
    log.setLevel(logging.INFO)
    log.propagate = False  # waitress gọi logging.basicConfig(): không in lặp qua root logger


class ApiError(Exception):
    """Lỗi từ back-end. `field`: tên ô bị sai do back-end chỉ ra (vd "semester"), hoặc None."""
    def __init__(self, status, message, field=None):
        super().__init__(message)
        self.status = status
        self.message = message
        self.field = field


def _log_call(method, path, kwargs, started, result):
    """Một dòng log, vd `GET /api/students {'q': 'an'} → 200, 3 bản ghi (12 ms)`."""
    sent = {k: v for k, v in (kwargs.get("params") or {}).items() if v} or kwargs.get("json")
    elapsed = (time.perf_counter() - started) * 1000
    log.info("%s %s%s → %s (%.0f ms)", method, path, f" {sent}" if sent else "", result, elapsed)


def _request(method, path, **kwargs):
    url = f"{BACKEND_URL}{path}"
    started = time.perf_counter()
    try:
        response = _session.request(method, url, timeout=API_TIMEOUT, **kwargs)
    except requests.RequestException as exc:  # không kết nối được, hết thời gian chờ, BACKEND_URL sai...
        if LOG_API:
            _log_call(method, path, kwargs, started, f"lỗi kết nối ({type(exc).__name__})")
        raise ApiError(503, f"Không kết nối được back-end tại {BACKEND_URL}. Hãy chạy backend/app.py "
                       "(Docker: docker compose up -d).")
    try:
        body = response.json()
    except ValueError:
        body = {}
    if LOG_API:
        result = str(response.status_code)
        if isinstance(body, list):
            result += f", {len(body)} bản ghi"
        elif not response.ok and isinstance(body, dict) and body.get("error"):
            result += f", {body['error']}"
        _log_call(method, path, kwargs, started, result)
    if not response.ok:
        if not isinstance(body, dict):
            body = {}
        message = body.get("error")
        field = body.get("field")
        raise ApiError(response.status_code, message or f"Back-end trả về lỗi HTTP {response.status_code}.",
                       field if isinstance(field, str) else None)
    return body


def get(path, params=None):
    return _request("GET", path, params=params)


def post(path, json):
    return _request("POST", path, json=json)


def put(path, json):
    return _request("PUT", path, json=json)


def delete(path):
    return _request("DELETE", path)
