
def log(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@log
def hello():
    print("Hello")

hello()