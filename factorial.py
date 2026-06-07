def factorial(n):
    if n == 1:
        return 1
    else:
        return n* factorial(n-1)

print(factorial(5))
print(factorial(6))

def fibonacci(n):
    if n == 1 or n == 0:
        return n
    else:
        return fibonacci(n-1)+ fibonacci(n-2)
    
print(fibonacci(6))

def sum_of_numbers(n):
    if n ==1 or n == 0:
        return n
    else:
        return n+sum_of_numbers(n-1)
    
print(sum_of_numbers(10))

def power(x, y):
    if y == 0:
        return 1
    elif y == 1:
        return x
    else:
        if y% 2 == 0:
            return power(x, y//2)* power(x, y//2)
        else:
            return (y* power(x, y//2)* power(x, y//2))

print(power(3, 6))