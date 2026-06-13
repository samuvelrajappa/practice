a = int(input("Enter a number: "))
def func():
    add = a + 10
    modify = add / 2
    result = modify + 0.25
    return result
a += 200
print(func())