n = int(input())
temp = n 
total = 0

while n > 0:
    digit = n % 10
    fact = 1
    for i in range(1, digit + 1):
        fact *= i
    total += fact
    n //= 10
    
if total == temp:
    print(f"{temp} is a strong number")
else:
    print(f"{temp} is not a strong number")