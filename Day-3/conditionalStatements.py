marks = int(input("Enter your marks: "))

if marks >= 91 and marks <= 100:
    print("O")
elif marks >= 81 and marks < 91:
    print("A+")
elif marks >= 71 and marks < 81:
    print("A")
elif marks >= 61 and marks < 71:
    print("B")
elif marks >= 51 and marks < 61:
    print("C")
else:
    print("Fail")