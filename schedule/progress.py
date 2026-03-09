from django.core.cache import cache

PROGRESS_KEY = "optimizer_progress"


def set_progress(percent, message, status="running"):
    cache.set(PROGRESS_KEY, {
        "percent": percent,
        "message": message,
        "status": status,
    })


def get_progress():
    return cache.get(PROGRESS_KEY, {
        "percent": 0,
        "message": "待機中です。",
        "status": "idle",
    })