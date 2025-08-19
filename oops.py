#Type Hinting
def add_numbers(a: int,b: int) -> int:
    return a + b
result = add_numbers(4,6)

print(result)
print(type(add_numbers))
print(type(result))
'''
O/P
10
<class 'function'>
<class 'int'>
'''
