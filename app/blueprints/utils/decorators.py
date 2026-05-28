# utils/decorators.py

def start_decorator(function):
    def wrapper():
        print("Starting...")
        function()
    return wrapper

def positive_number_decorator(function):
    def wrapper(number):
        if number <= 0:
            print("Error: Number must be positive")
            return None
        return function(number)
    return wrapper

def log(function):
    def wrapper(a, b):
        print("Calling function...")
        return function(a, b)
    return wrapper