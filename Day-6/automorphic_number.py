n = int(input())
square = n * n 

if square % 100 == n:
    print(f"{n} is an automorphic number")
else:
    print(f"{n} is not an automorphic number")