# def add(n):
#     total = 0
#     for i in range(1, n + 1):
#         total = total + i

#     print("Sum =", total)

# n = int(input("Enter a number: "))
# add(n)




def deco(func):
    def wrapper(flavor):
        print("before eating icecream")
        func(flavor)
        print("after eating icecream")
    return wrapper


@deco
def icecream(flavor):
    print(f"eating {flavor} ice cream")


icecream("strawberry")