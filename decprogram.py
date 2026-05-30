def Dec(func):
    def Inner(x,y):
        print('starting this functiom')
        func(x,y)
    return Inner

@Dec
def fun(a,b):
    print(a,b)
    print(a+b)
fun(10,20)