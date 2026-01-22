#Term Cgpa Function
def term_cgpa(total_point, total_credit):
    return total_point / total_credit

#Calculate Grade 
def grade_calculation(marks):
    if marks >= 80 and marks <= 100:
        return "A+"
    elif marks >= 75 and marks < 80:
        return "A"
    elif marks >= 70 and marks < 75:
        return "A-"
    elif marks >= 65 and marks < 70:
        return "B+"
    elif marks >= 60 and marks < 65:
        return "B"
    elif marks >= 55 and marks < 60:
        return "B-"
    elif marks >= 50 and marks < 55:
        return "C+"
    elif marks >= 45 and marks < 50:
        return "C"
    elif marks >= 40 and marks < 45:
        return "D"
    else:
        return "F"

#Grade report Function where we see our condition according to our cgpa
def grade_report(cgpa):
    if cgpa >= 4.00:
        return "Excellent Champ! Keep working"
    elif cgpa < 4.00 and cgpa >= 3.75:
        return "Very Good! Almost perfect"
    elif cgpa < 3.75 and cgpa >= 3.50:
        return "Good! Trying harder...."
    elif cgpa < 3.50 and cgpa >= 3.25:
        return "Keep trying! You are improving"
    elif cgpa < 3.25 and cgpa >= 3.00:
        return "Average"
    elif cgpa < 3.00 and cgpa >= 2.75:
        return "You are in probation!!!"
    else:
        return "Only ALLAH can help you now"
        

#Main funtion 
#We use main function because we need to show the main function everytime  when an oparation is done ..Main runnnig for (1-3) option but when we input 4 no option which is exit ...then the main function cannot be call and the function is terminated.
def menu():

    print("\n--- MENU ---")
    print("1. Check Grade (Marks)")
    print("2. Calculate Term CGPA")
    print("3. Check my Condition (CGPA Feedback)")
    print("4. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        marks = float(input("Enter your Marks (0-100): "))
        print(f"Your Grade is: {grade_calculation(marks)}")
        menu()  

    elif choice == "2":
        subject = int(input("How many subjects: "))
        total_point = 0
        total_credit = 0
        for i in range(subject):
            gpa = float(input(f"Enter the GPA for subject {i+1}: "))
            credit = float(input(f"Enter the Credit for subject {i+1}: "))
            total_point += gpa * credit
            total_credit += credit
        if total_credit > 0:
            cgpa = term_cgpa(total_point, total_credit)
            print(f"Your Term CGPA = {cgpa:.2f}")
        else:
            print("Error: Total credit cannot be zero")
        menu()  

    elif choice == "3":
        cgpa = float(input("Enter your CGPA: "))
        print(f"Your current condition according to your CGPA : {grade_report(cgpa)}")
        menu() 

    elif choice == "4":
        print("Exiting program!")
        return  

    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")
        menu() 

 
menu()
