#ladder ifelse
num=int(input("enter a number"))
if num==0:
    print("Zero is not accepted.")
elif num>=1:
    print("the number is positive")
elif num<1:
    print("the number is negative.")
else:
    print("invalid")

#nested if
grade=float(input("Enter your percentage: "))
if grade>=35 and grade<=100:
    print("you are selected in round1")
    grade2=float(input("Enter your percentage"))
    if grade2>=60 and grade2<=100: 
        print("you are selected in round2")
        grade3=float(input("Enter your percentage"))
        if grade3>=80 and grade3<=100:
            print("you are selected in final round")
    else:
        print("you are rejected in round2.")
else:
    print("You are not selected. ")



#match case
taste=input("Enter your food taste")
match taste:
    case "sweet":
        print("Chocolate")
    case "spicy":
        print("Chilly")
    case "bitter":
        print("bitter guard")
    case _:
        print("invalid")

