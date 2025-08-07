import functools
import time

# A custom decorator @timeit that measures and prints the execution time of any function it wraps
def timeit(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"Execution time of {func.__name__} was {(end_time - start_time):.3f} seconds!")
        return result
    return wrapper

@timeit
def calculate_primes(upper_limit):
    prime_numbers = []
    for num in range(2, upper_limit + 1):
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            prime_numbers.append(num)
    return prime_numbers

print(len(calculate_primes(1000000)))