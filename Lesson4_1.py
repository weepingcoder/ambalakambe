num = int(input("Enter a number: "))

if num % 2 == 0 and num >=100:
    print("The number is even and large")
elif num % 2 == 0 and num < 100:
    print("The number is even and small.")
elif num % 2 != 0 and num >= 100 :
    print("The number is odd and large")
else:
    print("The number is odd and small")