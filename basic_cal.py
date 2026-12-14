# Basic calculator 

print("Welcome To The Basic Calculator")

# Give the user Input the Number
first_num = int(input("Enter The First Number: "))
sec_num = int(input("Enter The Second Number: "))
opretor = input("+,-,*,/,% : ")

# Bulid Basic Logic to write the code using loop and if condations
while opretor == opretor:  #this is not good right check with right 
    if opretor == "+":
        add = first_num + sec_num
        print("Addition is: ",add)
        # continue
    elif opretor == "-":
        sub = first_num - sec_num
        print("Subtractions is: ",sub)
        # continue
    elif opretor == "/":
        div = first_num / sec_num
        print("Division is: ",div)
        # continue
    elif opretor == "*":
        mul = first_num * sec_num
        print("Multplication is: ",mul)
        # continue
    elif opretor == "%":
        modu = first_num % sec_num
        print("Remanider is: ",modu)
        # continue
    else:
        print("Wrong! Opretor pls chose this (+,-,/,*,%)")
        exit