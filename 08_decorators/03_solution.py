import time


# Cache decorator
def cache(func):
    cache_results = {}
    def wrapper(*args):
        key = ":".join(str(arg) for arg in args)
        cache_result = cache_results.get(key)
        
        if cache_result:
            return cache_result
        else:
            result = func(*args)
            cache_results[key] = result
            return result
    return wrapper

@cache
def addlargenums(n, m):
    time.sleep(5)
    return n + m

print(addlargenums(10, 5))
print(addlargenums(10, 5))
print(addlargenums(10, 7))
