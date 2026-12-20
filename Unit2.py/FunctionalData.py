def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

nums = list(map(int, input("Enter numbers: ").split()))

print("Factorial:", factorial(5))
print("Fibonacci:", [fibonacci(i) for i in range(5)])
print("Sum:", sum(nums))
print("Even:", list(filter(lambda x: x % 2 == 0, nums)))
print("Square:", list(map(lambda x: x*x, nums)))