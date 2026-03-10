def add(a,b):
    return a+b
a=(1,2,3,8)
b=(2,3,4,5)
print(list(map(add,a,b)))

def square (n):
    return n*n
print("The square of", a, "is", list(map(square, a)))