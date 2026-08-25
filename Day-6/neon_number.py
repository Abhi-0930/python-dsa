n = int(input())
temp = n 
sum = 0
square = n ** 2

while square > 0:
    digit = square % 10
    sum += digit
    square //= 10
    
if sum == temp:
    print(f"{temp} is a neon number")
else:
    print(f"{temp} is not a neon number")