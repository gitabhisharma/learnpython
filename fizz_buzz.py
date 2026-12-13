# Write program to division of 5 then print fizz and division of 3 print buzz other wise print i all number


# Difine the funcation to solve this 
def fizz_buzz():
    # user input to get the number range
    num = int(input("Enter the range of number: "))

    n = 0
    while n < num:
        n += 1
        if n % 5 == 0 and n % 3 == 0:
            print("fizz_buzz")
        elif n % 3 == 0:
            print("buzz")
        elif n % 5 ==0:
            print("fizz")
        else:
            print(n)

# call the funcations
fizz_buzz()