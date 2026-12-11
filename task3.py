import math 

while True:
    try:
        user_input = float(input("Enter a number: "))
        if not math.isfinite(user_input):
            raise ValueError
        else:
            print(user_input*2)
            break
    except ValueError:
        print("Retry....")