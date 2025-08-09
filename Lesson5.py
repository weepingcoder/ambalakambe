while True:
    user_input = input("Enter a number or 'stop' to quit.")

    if user_input.lower() == "stop":
        print("Adios")
        break

    num = int(user_input)
    
    if num % 2 == 0 and num >=100:
        print("Even and large")
    elif num % 2 == 0 and num < 100:
        print("Even and small")
    elif num % 2 !=0 and num >= 100:
        print("Odd and large")
    else:
        print("odd and small")