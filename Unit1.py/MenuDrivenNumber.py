n = int(input("Enter number: "))

# Prime check
if n > 1 and all(n % i != 0 for i in range(2, n)):
    print("Prime")
else:
    print("Not Prime")

# Armstrong
s = sum(int(i)**3 for i in str(n))
print("Armstrong" if s == n else "Not Armstrong")

# Palindrome
print("Palindrome" if str(n) == str(n)[::-1] else "Not Palindrome")

# GCD and LCM
import math
a = int(input("Enter a: "))
b = int(input("Enter b: "))
print("GCD:", math.gcd(a, b))
print("LCM:", math.lcm(a, b))

# Pattern
for i in range(1, 5):
    print(" " * (4-i) + " ".join(str(j) for j in range(1, i+1)))