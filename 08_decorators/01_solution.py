import time


# Calculate excute time decorator
def excutetime(fun):
    def wrapper(*args, **kwargs):
        start = time.time()
        res = fun(*args, **kwargs)
        end = time.time()
        print(f"{fun.__name__} ran in {end - start} time")
        return res
    return wrapper

@excutetime
def largenumcal(n):
    time.sleep(n)
    return 1
    
val = largenumcal(5)    
print(val)
