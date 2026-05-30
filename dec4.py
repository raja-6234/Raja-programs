import functools
# def Dec(func):
#     @functools.wraps(func)
#     def Inner():
#         func()
#     return Inner
# @Dec
# def fun():
#     """"This is Docstring"""
#     print("Hello")
# print(fun.__doc__)
# print(fun.__name__)

def timer(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        start=time.asctime()
        start=time.time()
        print("started: ", start)
        print(f'sum:{func(*args,**kwargs)}')
        end=time.time()
        print(f'End:{end}')
        print("Time taken: ",end-start)
@timer
def add(x,y):
    """This is a docstring"""
    su=0
    for i in range(1,x+y,y+1):
        su=su+i
    return su
add(100000,200000)
print(add.__doc__)
print(time.asctime())
print(list(time.asctime().split()))