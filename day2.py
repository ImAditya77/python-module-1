#print("Hello, World!")

# message = "hello python"
# print(message)

# my_variable = [1, 2, 3, 4, 5]
# my_variable.append(6)
# print(my_variable)

# marks = [90, 80, 70, 60, 50]
# marks[2:4] = [75, 65]
# print(marks)
# print(marks[1:4])
# print(marks[4:1:-1])



# marks = 80

# if marks >= 90:
#     print("A grade")
# elif 90 > marks >= 80:
#     print("B grade")
# elif 80 > marks >= 70:
#     print("C grade")
# else:
#     print("D grade")   

# for i in range(1, 11):
#     print(i)    

# age=int(input("Enter your age: "))
# if age >= 18:
#     if age >= 60:
#         print("You are a senior citizen.")
#     else:
#         print("You are an adult.")

# age = int(input("Enter your age: "))
# license = input("Do you have a driving license? (yes/no): ")
# if age >= 18:
#     if license.lower() == "yes":
#         print("You are eligible to drive.")
#     else:
#         print("You need a driving license to drive.")
# else:
#     print("You are not eligible to drive.")

def calculate_area(lenght, breadth):
    return lenght * breadth

x=calculate_area(5, 10)
print(x)
