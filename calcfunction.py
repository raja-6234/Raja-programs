def calc():
    a=int(input())
    b=int(input())
    def add():
        return a+b
    def sub():
        return a-b
    def mul():
        return a*b
    def div():
        return a//b
    def mod():
        return a%b
    n=input("Enter your choice")
    if n=='+':
        print(add())
    elif n=='-':
        print(sub())
    elif n=='*':
        print(mul())
    elif n=='//':
        print(div())
    elif n=='%':
        print(mod())
calc()
