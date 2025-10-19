# a = 12
# if( a > 2):
#     print("First")
# elif(a > 10):
#     print("Second")
# elif(a > 20):
#     print("Third")
# else:
#     print("Fourth")
    
# if(a < 50):
#     print("Fifth")

# b = 20
# if b != 15:
#     print("Hello")
# else:
#     print("Good")

# a = 5
# b = 10
# c = 20

# if((a == 5 or b < 2) and c == 15):
#     print("Hello")
# else:
#     print("Good")

# username = input("Enter your username: ")
# password = input("Enter your password: ")
# re_enter_username = input("Enter your username again: ")
# re_enter_password = input("Enter your password again: ")
# if(username == re_enter_username and password == re_enter_password):
#     print("Login successful")
# else:
#     print("Incorrect login details")

# 70 - 100 = Excelllent
# 60 - 69 = Good
# 50 - 59 = Average
# 45 - 49 = Fair
# 40 - 44 = Poor
# 0 - 39 = Fail
# Less than 0 or greater than 100 = Out of range
score = int(input("Enter your score: "))
if(70 <= score and score <= 100):
    print("Excellent")
elif(60 <= score <= 69):
        print("Good")
elif(50 <= score <= 59):
        print("Average")
elif(45 <= score <= 49):
        print("Fair")
elif(40 <= score <= 44):
        print("Poor")
elif(0 <= score <= 39):
        print("Fail")
else:
    print("Out of range")