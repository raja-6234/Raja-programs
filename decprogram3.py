def repeat(x):
    def Dec(func):
        def inner():
            for i in range(x):
                func()
        return inner
    return Dec
@repeat(4)
def greet():
    print("Hello")
greet()