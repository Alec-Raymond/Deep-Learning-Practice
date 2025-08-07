from contextlib import contextmanager

# A simple context manager that can be used in a with statement to suppress all exceptions of a specific type within its block.

class Suppress:
    def __init__(self, exc_type):
        self.exc_type = exc_type
        
    def __enter__(self):
        return None
    
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None and issubclass(exc_type, self.exc_type):
            print(f"Supressing {exc_type.__name__}")
            return True
        return False
    
    
@contextmanager
def Suppress_func(exc_type):
    try:
        yield
    except exc_type:
        print(f"Supressing {exc_type.__name__}")
    

with Suppress(ValueError):
    print("Inside the block, about to cause an error...")
    int("hello") # This will raise a ValueError
    print("This line will NOT be reached.")

print("Code continues running after the 'with' block! Success!\n")

with Suppress_func(ValueError):
    print("Inside the block, about to cause an error...")
    int("hello") # This will raise a ValueError
    print("This line will NOT be reached.")

print("Code continues running after the 'with' block! Success!\n")