# # from functools import reduce
# # lst=['p','y','t','h','o','n']
# # k=reduce(lambda x,y:x+y,lst)
# # print(k)
#
# # def Dec(func):
# #     def Inner():
# #         print("start")
# #         func()
# #         print("end")
# #     return Inner
# # @Dec
# # def fun():
# #     print("Hello")
# def Dec(func):
#     def Inner(name):
#         print("start")
#         func(name)
#         print("end")
#     return Inner
#
# @Dec
# def fun(name):
#     print("Hello",name)
# def fun():
#     return 2
# fun("Ravi")
# def Dec(func):
#     def Inner():
#         result=func()
#         return result*2
#     return Inner
# @Dec5
# print(fun())

# user_role="student"
#
# def Dec(func):
#     def Inner():
#         if user_role!="admin":
#             print("access denied")
#         else:
#             func()
#     return Inner


# @Dec
# def fun():
#     print('records displayed')
# fun()
# df Dec(func):
#     def Inner():
#         result=func()
#         return result.upper()
#     return Inner
# @Dec
# def fun():
#     return "hello world"
# print(fun())

def Dec(func):
    count=0
    def Inner():
        nonlocal count
        count+=1
        print(f'called {count} time(s)')
        func()
    return Inner

@Dec
def fun():
    print("hello")

fun()
fun()
fun()