import time
from functools import wraps


def retrys(attempts=3, delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == attempts-1:
                        raise
                    print(f"Attempt {attempt + 1} failed. Retrying in {delay**2}s...")
                    time.sleep(delay**2)
        return wrapper
    return decorator


@retrys(attempts=3, delay=1)
def api_call():
    import random
    if random.random() < 0.7:
        raise ConnectionError("Failed to connect")
    return "success"

print(api_call())
