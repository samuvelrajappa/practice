a = 1000
def func():
    add = a + 1000
    modify = add / 2
    result = modify + 0.25
    return result
a += 200
print(func())