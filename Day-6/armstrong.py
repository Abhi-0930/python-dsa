n = int(input())
temp = n
sum = 0
length = len(str(n))

while temp > 0:
    digit = temp % 10
    sum += digit ** length
    temp //= 10

if sum == int(n):
    print("Armstrong")
else:
    print("Not an Armstrong")