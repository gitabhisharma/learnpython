# write a program to create a basic calculater

# In this project we leran the basic concept of programar to user input

print("Welcome To Basic Calculeter")
print("Enter the Input")

# create a operation funcation to what perfrom
operator = input("+,-,*,/,%")

# If you write the code tis type the compiler throw the error is NoneType Operand 
# first_num = print("Enter The First Number:",input())
# second_num = print("Enter The Second Number:",input())

# Right Aproches is this to print the Enter Input Statement 
# Write the code to Ask to user input
first_num = int(input("Enter The First Number: "))
second_num = int(input("Enter The Second Number: "))


# Calculete the funcation gevien user input or operations
# user_input = first_num * second_num

# And final the print result to operations
# print("The Mulatipilaction is:",user_input)


# We Build Logic To  Perform the Operation on calculater
while(operator):
    if first_num and second_num:
        user_input = operator
        user_input = first_num * second_num
        print(user_input)
    else:
        user_input = first_num + second_num
        print(user_input)
exit
