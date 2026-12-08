# Print Mark an prcentage 

# User Input for our marks in different subjects
# hindi = int(input("Enter your hindi marks: "))
# english = int(input("Enter ypour english marks: "))
# maths = int(input("Enter your maths marks: "))
# science = int(input("Enter your science marks: "))
# social_science = int(input("Enter your social science marks: "))

# Fix the user input between 0 to 100 each subject
while total_marks:
    if hindi < 0 or hindi >= 100:
        hindi = int(input("Please Enter The Hindi marks: "))
    elif english < 0 or english >= 100:
        english = int(input("Enter The english marks: "))
    elif maths < 0 or maths >= 100:
        maths = int(input("Enter The maths marks: "))
    elif science < 0 or science >= 100:
        science = int(input("Enter The Science marks: "))
    elif social_science <0 or social_science  >= 100:
        social_science = int(input("Enter The Social Science marks: "))
    else:
        total_marks = False


# Calculate the total marks but not print directly
total_marks = hindi + english + maths + science + social_science

# claculating the marks and precentage
if total_marks >=0 and total_marks <= 500:
    print("Welcom to The Marks Percentage Calculator")

    # For First Devision
    if total_marks >= 450:
        print("Your Total Marks is:",total_marks)
        print("Percentage is:", (total_marks/500)*100,"%")
        print("Congratulations! 1st Devision")
    # For second Devision
    elif total_marks <= 449 and total_marks >= 350:
        print("Your Total Marks is:",total_marks)
        print("Percentage is:", (total_marks/500)*100,"%")
        print("Congratulations! 2nd Devision")
    # For third DEcision
    elif total_marks <= 349 and total_marks >= 250:
        print("Your Total Marks is:",total_marks)
        print("Percentage is:", (total_marks/500)*100,"%")
        print("Congratulations! 3rd Devision")
    # For fail All Studet
    elif total_marks <= 249 and total_marks >= 0:
        print("Your Total Marks is:",total_marks)  
        print("Percentage is:", (total_marks/500)*100,"%")
        print("Sorry! You are Fail")   
else:
    print("Please Enter The Valid Marks Between 0 to 500:")